# S30 script API reference

## Family: ui (2349 entries)

<a id="_GetActiveTabPanel"></a>
### _GetActiveTabPanel

```
var _GetActiveTabPanel( var menu, bool validate = true )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="_HasActiveTabPanel"></a>
### _HasActiveTabPanel

```
bool _HasActiveTabPanel( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="_IsMenuThinkActive"></a>
### _IsMenuThinkActive

```
bool _IsMenuThinkActive(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="_OnTab_NavigateBack"></a>
### _OnTab_NavigateBack

```
bool _OnTab_NavigateBack( var unusedNull )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="_SetRosterHeaderToolTip"></a>
### _SetRosterHeaderToolTip

```
void _SetRosterHeaderToolTip( var panel, string toolTipText, string actionText1, string actionText2 = "", string actionText3 = "" )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_private_match_team_rosters.nut`

<a id="_ToolTips_ClearToolTipData"></a>
### _ToolTips_ClearToolTipData

```
void _ToolTips_ClearToolTipData( var element )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/sh_tooltips.nut`

<a id="_ToolTips_GetToolTipData"></a>
### _ToolTips_GetToolTipData

```
ToolTipData _ToolTips_GetToolTipData( var element )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/sh_tooltips.nut`

<a id="_ToolTips_HasToolTipData"></a>
### _ToolTips_HasToolTipData

```
bool _ToolTips_HasToolTipData( var element )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/sh_tooltips.nut`

<a id="_ToolTips_SetToolTipData"></a>
### _ToolTips_SetToolTipData

```
void _ToolTips_SetToolTipData( var element, ToolTipData toolTipData )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/sh_tooltips.nut`

<a id="Accesibility_FormatDuration"></a>
### Accesibility_FormatDuration

```
string Accesibility_FormatDuration( int inputAsInt )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_accessibility_dialog.nut`

<a id="Accesibility_STTFormatDurationDays"></a>
### Accesibility_STTFormatDurationDays

```
string Accesibility_STTFormatDurationDays( bool plural )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_accessibility_dialog.nut`

<a id="AccessibilityHint"></a>
### AccessibilityHint

```
void AccessibilityHint( int hintType )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_accessibility_dialog.nut`

<a id="AccessibilityHintReset"></a>
### AccessibilityHintReset

```
void AccessibilityHintReset( int hintType = -1 )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_accessibility_dialog.nut`

<a id="ActivateTab"></a>
### ActivateTab

```
void ActivateTab( TabData tabData, int tabIndex, bool userDriven = false, bool reportCurrent = true )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="ActivateTabNext"></a>
### ActivateTabNext

```
void ActivateTabNext( TabData tabData )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="ActivateTabPrev"></a>
### ActivateTabPrev

```
void ActivateTabPrev( TabData tabData )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="AddButtonEventHandler"></a>
### AddButtonEventHandler

```
void AddButtonEventHandler( var button, int event, void functionref( var ) func )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="AddButtonNavigationEventHandler"></a>
### AddButtonNavigationEventHandler

```
void AddButtonNavigationEventHandler( var button, int eventType, string destinationUrl = "", void functionref( var ) activateFunc = null, bool functionref() isAvailableFunc = null, string actionName = "" )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="AddCallback_LobbyPlaylist_OnSelectedPlaylistChanged"></a>
### AddCallback_LobbyPlaylist_OnSelectedPlaylistChanged

```
void AddCallback_LobbyPlaylist_OnSelectedPlaylistChanged( void functionref( string ) callbackFunc )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_lobby_playlist_utility.nut`

<a id="AddCallback_LobbyPlaylist_OnSelectedPlaylistModsChanged"></a>
### AddCallback_LobbyPlaylist_OnSelectedPlaylistModsChanged

```
void AddCallback_LobbyPlaylist_OnSelectedPlaylistModsChanged( void functionref( string ) callbackFunc )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_lobby_playlist_utility.nut`

<a id="AddCallback_LobbyPlaylist_OnSelectedUISlotChanged"></a>
### AddCallback_LobbyPlaylist_OnSelectedUISlotChanged

```
void AddCallback_LobbyPlaylist_OnSelectedUISlotChanged( void functionref( string ) callbackFunc )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_lobby_playlist_utility.nut`

<a id="AddCallback_OnCustomMatchGameModeChanged"></a>
### AddCallback_OnCustomMatchGameModeChanged

```
void AddCallback_OnCustomMatchGameModeChanged( void functionref( CustomMatchCategory ) callbackFunc )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

<a id="AddCallback_OnCustomMatchLobbyDataChanged"></a>
### AddCallback_OnCustomMatchLobbyDataChanged

```
void AddCallback_OnCustomMatchLobbyDataChanged( void functionref( CustomMatch_LobbyState ) callbackFunc )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

<a id="AddCallback_OnCustomMatchPlayerDataChanged"></a>
### AddCallback_OnCustomMatchPlayerDataChanged

```
void AddCallback_OnCustomMatchPlayerDataChanged( void functionref( CustomMatch_LobbyPlayer ) callbackFunc )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

<a id="AddCallback_OnCustomMatchPlaylistsUpdated"></a>
### AddCallback_OnCustomMatchPlaylistsUpdated

```
void AddCallback_OnCustomMatchPlaylistsUpdated( void functionref( array<CustomMatchCategory> ) callbackFunc )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

<a id="AddCallback_OnCustomMatchSettingChanged"></a>
### AddCallback_OnCustomMatchSettingChanged

```
void AddCallback_OnCustomMatchSettingChanged( string setting, void functionref( string, string ) callbackFunc )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

<a id="AddCallback_OnCustomMatchStatsPushed"></a>
### AddCallback_OnCustomMatchStatsPushed

```
void AddCallback_OnCustomMatchStatsPushed( void functionref( int, CustomMatch_MatchSummary ) callbackFunc )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

<a id="AddCallback_OnPartyMemberAdded"></a>
### AddCallback_OnPartyMemberAdded

```
void AddCallback_OnPartyMemberAdded( void functionref() callbackFunc )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="AddCallback_OnPartyMemberRemoved"></a>
### AddCallback_OnPartyMemberRemoved

```
void AddCallback_OnPartyMemberRemoved( void functionref() callbackFunc )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="AddCallback_OnProgressionTrayClosed"></a>
### AddCallback_OnProgressionTrayClosed

```
void AddCallback_OnProgressionTrayClosed( void functionref() callbackFunc )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/progression_tray.nut`

<a id="AddCallback_OnProgressionTrayOpened"></a>
### AddCallback_OnProgressionTrayOpened

```
void AddCallback_OnProgressionTrayOpened( void functionref() callbackFunc )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/progression_tray.nut`

<a id="AddCallback_OnSeasonalDataUpdated"></a>
### AddCallback_OnSeasonalDataUpdated

```
void AddCallback_OnSeasonalDataUpdated( void functionref() callbackFunc )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_season_style.gnut`

<a id="AddCallback_OnTabChanged"></a>
### AddCallback_OnTabChanged

```
void AddCallback_OnTabChanged( void functionref() callbackFunc )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="AddCallback_OnTabWillChange"></a>
### AddCallback_OnTabWillChange

```
void AddCallback_OnTabWillChange( void functionref( TabData tabData, int tabIndex ) callbackFunc )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="AddCallback_OnTopLevelCustomizeContextChanged"></a>
### AddCallback_OnTopLevelCustomizeContextChanged

```
void AddCallback_OnTopLevelCustomizeContextChanged( var panel, void functionref( var ) callbackFunc )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="AddCallback_OnUpdateTooltip"></a>
### AddCallback_OnUpdateTooltip

```
void AddCallback_OnUpdateTooltip( int style, void functionref(int style, ToolTipData) func )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/sh_tooltips.nut`

<a id="AddCallback_UI_FeatureTutorialDialog_OnClose"></a>
### AddCallback_UI_FeatureTutorialDialog_OnClose

```
void AddCallback_UI_FeatureTutorialDialog_OnClose( void functionref( string ) func, string ruleSet )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/feature_tutorial.nut`

<a id="AddCallback_UI_FeatureTutorialDialog_PopulateTabsForMode"></a>
### AddCallback_UI_FeatureTutorialDialog_PopulateTabsForMode

```
void AddCallback_UI_FeatureTutorialDialog_PopulateTabsForMode( array< featureTutorialTab > functionref() func, string ruleSet )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/feature_tutorial.nut`

<a id="AddCallback_UI_FeatureTutorialDialog_SetHeader"></a>
### AddCallback_UI_FeatureTutorialDialog_SetHeader

```
void AddCallback_UI_FeatureTutorialDialog_SetHeader( string functionref() func, string ruleSet )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/feature_tutorial.nut`

<a id="AddCallback_UI_FeatureTutorialDialog_SetTitle"></a>
### AddCallback_UI_FeatureTutorialDialog_SetTitle

```
void AddCallback_UI_FeatureTutorialDialog_SetTitle( string functionref() func, string ruleSet )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/feature_tutorial.nut`

<a id="AddCallback_UserInfoUpdated"></a>
### AddCallback_UserInfoUpdated

```
void AddCallback_UserInfoUpdated( void functionref( string, string ) callbackFunc )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="AddCallbackAndCallNow_UserInfoUpdated"></a>
### AddCallbackAndCallNow_UserInfoUpdated

```
void AddCallbackAndCallNow_UserInfoUpdated( void functionref( string, string ) callbackFunc )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="AddDialogButton"></a>
### AddDialogButton

```
DialogButtonData AddDialogButton( DialogData dialogData, string label, void functionref() activateFunc = null, string focusMessage = "", bool startFocused = false )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_dialog.nut`

<a id="AddDialogButtonEx"></a>
### AddDialogButtonEx

```
DialogButtonData AddDialogButtonEx( DialogData dialogData, string label, void functionref( table payload ) activateFuncEx = null, string focusMessage = "", bool startFocused = false, table payload = {} )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_dialog.nut`

<a id="AddDialogFooter"></a>
### AddDialogFooter

```
void AddDialogFooter( DialogData dialogData, string label )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_dialog.nut`

<a id="AddDialogMenu"></a>
### AddDialogMenu

```
var AddDialogMenu( string blockName, asset resourceFile, void functionref( var ) initFunc = null, string displayName = "", string routeDescription = "", string routeOwnerName = "" )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_utility.gnut`

<a id="AddDialogPCBackButton"></a>
### AddDialogPCBackButton

```
void AddDialogPCBackButton( DialogData dialogData )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_dialog.nut`

<a id="AddEventHandlerToButton"></a>
### AddEventHandlerToButton

```
void AddEventHandlerToButton( var menu, string buttonName, int event, void functionref( var ) func )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="AddEventHandlerToButtonClass"></a>
### AddEventHandlerToButtonClass

```
void AddEventHandlerToButtonClass( var menu, string classname, int event, void functionref( var ) func )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="AddHeaderOnlyTab"></a>
### AddHeaderOnlyTab

```
TabDef AddHeaderOnlyTab( var parentPanel, string tabTitle, asset icon = $"" )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="AddItemToFakeOffer"></a>
### AddItemToFakeOffer

```
void AddItemToFakeOffer( GRXScriptOffer offer, ItemFlavor itemFlav )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_store_inspect.nut`

<a id="AddKeyBindEvent"></a>
### AddKeyBindEvent

```
void AddKeyBindEvent( string key, string binding, string oldBinding = "" )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_controls_pc.nut`

<a id="AddLevelDevCommand"></a>
### AddLevelDevCommand

```
void AddLevelDevCommand( string label, string command )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_dev.nut`

<a id="AddMenu"></a>
### AddMenu

```
var AddMenu( string blockName, asset resourceFile, void functionref( var ) initFunc = null, string displayName = "", string routeDescription = "", string routeOwnerName = "" )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_utility.gnut`

<a id="AddMenuElementsByClassname"></a>
### AddMenuElementsByClassname

```
void AddMenuElementsByClassname( var menu, string classname )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="AddMenuEventHandler"></a>
### AddMenuEventHandler

```
void AddMenuEventHandler( var menu, int event, void functionref() func )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="AddMenuFooterNavigateBackOption"></a>
### AddMenuFooterNavigateBackOption

```
void AddMenuFooterNavigateBackOption( var menu, int alignment, int input, bool clickable, string gamepadLabel = " ", string mouseLabel = " ", void functionref( var ) activateFunc = null, bool functionref() conditionCheckFunc = null, void functionref( InputDef ) updateFunc = null, table routeNavigation = { routeNavigationEdge = true, routeActionKind = " ", routeActionName = " " } )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="AddMenuFooterOption"></a>
### AddMenuFooterOption

```
InputDef AddMenuFooterOption( var menu, int alignment, int input, bool clickable, string gamepadLabel, string mouseLabel = "", void functionref( var ) activateFunc = null, bool functionref() conditionCheckFunc = null, void functionref( InputDef ) updateFunc = null, table ornull routeNavigation = null )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_footer.nut`

<a id="AddMenuThinkFunc"></a>
### AddMenuThinkFunc

```
void AddMenuThinkFunc( var menu, void functionref( var ) func )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="AddMenuVarChangeHandler"></a>
### AddMenuVarChangeHandler

```
void AddMenuVarChangeHandler( string varName, void functionref() func )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="AddOverlayMenu"></a>
### AddOverlayMenu

```
var AddOverlayMenu( string blockName, asset resourceFile, void functionref( var ) initFunc = null, string displayName = "", string routeDescription = "", string routeOwnerName = "" )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_utility.gnut`

<a id="AddPanel"></a>
### AddPanel

```
var AddPanel( var menu, string panelName, void functionref( var ) initFunc = null, string routeDescription = "", string routeOwnerName = "" )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_utility.gnut`

<a id="AddPanelBackEventHandler"></a>
### AddPanelBackEventHandler

```
void AddPanelBackEventHandler( var panel, int event, bool functionref( var panel ) func )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="AddPanelEventHandler"></a>
### AddPanelEventHandler

```
void AddPanelEventHandler( var panel, int event, void functionref( var panel ) func )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="AddPanelEventHandler_FocusChanged"></a>
### AddPanelEventHandler_FocusChanged

```
void AddPanelEventHandler_FocusChanged( var panel, void functionref( var panel, var oldFocus, var newFocus ) func )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="AddPanelFooterNavigateBackOption"></a>
### AddPanelFooterNavigateBackOption

```
void AddPanelFooterNavigateBackOption( var panel, int alignment = LEFT, int input = BUTTON_B, bool clickable = true, string gamepadLabel = " ", string mouseLabel = " ", void functionref( var ) activateFunc = null, bool functionref() conditionCheckFunc = null, void functionref( InputDef ) updateFunc = null, table routeNavigation = { routeNavigationEdge = true, routeActionKind = " ", routeActionName = " " } )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="AddPanelFooterNavigateCloseOption"></a>
### AddPanelFooterNavigateCloseOption

```
void AddPanelFooterNavigateCloseOption( var panel, int alignment = LEFT, int input = BUTTON_B, bool clickable = true, string gamepadLabel = " ", string mouseLabel = " ", void functionref( var ) activateFunc = null, bool functionref() conditionCheckFunc = null, void functionref( InputDef ) updateFunc = null, table routeNavigation = { routeNavigationEdge = true, routeActionKind = " ", routeActionName = " " } )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="AddPanelFooterNavigationOption"></a>
### AddPanelFooterNavigationOption

```
void AddPanelFooterNavigationOption( var panel, int alignment = LEFT, int input = BUTTON_B, bool clickable = true, string gamepadLabel = " ", string mouseLabel = " ", void functionref( var ) activateFunc = null, bool functionref() conditionCheckFunc = null, void functionref( InputDef ) updateFunc = null, table routeNavigation = { routeNavigationEdge = true, routeActionKind = " " } )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="AddPanelFooterOption"></a>
### AddPanelFooterOption

```
InputDef AddPanelFooterOption( var panel, int alignment, int input, bool clickable, string gamepadLabel, string mouseLabel = "", void functionref( var ) activateFunc = null, bool functionref() conditionCheckFunc = null, void functionref( InputDef ) updateFunc = null, table ornull routeNavigation = null )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_footer.nut`

<a id="AddPopupMenu"></a>
### AddPopupMenu

```
var AddPopupMenu( string blockName, asset resourceFile, void functionref( var ) initFunc = null, string displayName = "", string routeDescription = "", string routeOwnerName = "" )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_utility.gnut`

<a id="AddTab"></a>
### AddTab

```
TabDef AddTab( var parentPanel, var panel, string tabTitle, asset icon = $"" )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="AddUICallback_KeyBindSet"></a>
### AddUICallback_KeyBindSet

```
void AddUICallback_KeyBindSet( void functionref( string, string ) callbackFunc )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_vscript.gnut`

<a id="AddUICallback_LevelLoadingFinished"></a>
### AddUICallback_LevelLoadingFinished

```
void AddUICallback_LevelLoadingFinished( void functionref() callback )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="AddUICallback_LevelShutdown"></a>
### AddUICallback_LevelShutdown

```
void AddUICallback_LevelShutdown( void functionref() callback )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="AddUICallback_OnLevelInit"></a>
### AddUICallback_OnLevelInit

```
void AddUICallback_OnLevelInit( void functionref() callbackFunc )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_vscript.gnut`

<a id="AddUICallback_OnResolutionChanged"></a>
### AddUICallback_OnResolutionChanged

```
void AddUICallback_OnResolutionChanged( void functionref() callbackFunc )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="AddUICallback_UIShutdown"></a>
### AddUICallback_UIShutdown

```
void AddUICallback_UIShutdown( void functionref() callbackFunc )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_vscript.gnut`

<a id="AdvanceMenu"></a>
### AdvanceMenu

```
void AdvanceMenu( var newMenu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="AdvanceMenuEventHandler"></a>
### AdvanceMenuEventHandler

```
void functionref( var ) AdvanceMenuEventHandler( var )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="AdvanceSurvivalInventoryMenu"></a>
### AdvanceSurvivalInventoryMenu

```
void AdvanceSurvivalInventoryMenu( int tabIndex = 0 )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_survival_inventory.nut`

<a id="AIMT_BTN_ADD"></a>
### AIMT_BTN_ADD

```
const int AIMT_BTN_ADD = 4
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/menu_aimt.nut`

<a id="AIMT_BTN_DNG"></a>
### AIMT_BTN_DNG

```
const int AIMT_BTN_DNG = 2
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/menu_aimt.nut`

<a id="AIMT_BTN_GOLD"></a>
### AIMT_BTN_GOLD

```
const int AIMT_BTN_GOLD = 3
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/menu_aimt.nut`

<a id="AIMT_BTN_PRI"></a>
### AIMT_BTN_PRI

```
const int AIMT_BTN_PRI = 1
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/menu_aimt.nut`

<a id="AIMT_BTN_SEC"></a>
### AIMT_BTN_SEC

```
const int AIMT_BTN_SEC = 0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/menu_aimt.nut`

<a id="AimT_UI_ArmoryCatalogBegin"></a>
### AimT_UI_ArmoryCatalogBegin

```
void AimT_UI_ArmoryCatalogBegin(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt_armory.nut`
- Client -> UI

<a id="AimT_UI_ArmoryCatalogEnd"></a>
### AimT_UI_ArmoryCatalogEnd

```
void AimT_UI_ArmoryCatalogEnd(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt_armory.nut`

<a id="AimT_UI_ArmoryCatalogWeapon"></a>
### AimT_UI_ArmoryCatalogWeapon

```
void AimT_UI_ArmoryCatalogWeapon( string cat, string ref, string name )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt_armory.nut`

<a id="AimT_UI_ArmoryCategory"></a>
### AimT_UI_ArmoryCategory

```
void AimT_UI_ArmoryCategory( string id, string label )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt_armory.nut`

<a id="AimT_UI_ArmoryMod"></a>
### AimT_UI_ArmoryMod

```
void AimT_UI_ArmoryMod( string point, string ref, string name, int tier )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt_armory.nut`

<a id="AimT_UI_ArmoryPoint"></a>
### AimT_UI_ArmoryPoint

```
void AimT_UI_ArmoryPoint( string point )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt_armory.nut`

<a id="AimT_UI_ArmoryWeaponBegin"></a>
### AimT_UI_ArmoryWeaponBegin

```
void AimT_UI_ArmoryWeaponBegin( string weapon )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt_armory.nut`

<a id="AimT_UI_ArmoryWeaponEnd"></a>
### AimT_UI_ArmoryWeaponEnd

```
void AimT_UI_ArmoryWeaponEnd( string weapon, bool ok )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt_armory.nut`

<a id="AimT_UI_Available"></a>
### AimT_UI_Available

```
bool AimT_UI_Available(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt.nut`
- Switched off by the constant. When on, the trainer exists only on a playlist that sets aimt2_mode.

<a id="AimT_UI_BackdropReady"></a>
### AimT_UI_BackdropReady

```
void AimT_UI_BackdropReady( string pak )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt.nut`

<a id="AimT_UI_BgReady"></a>
### AimT_UI_BgReady

```
void AimT_UI_BgReady( int i )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt.nut`

<a id="AimT_UI_Btn"></a>
### AimT_UI_Btn

```
vector AimT_UI_Btn( var rui, string p, string s, int kind, bool on, bool hov, float a = 1.0, bool stripes = true )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt.nut`
- Apex button: plate, light gradient, bottom bar and outline from <p>Bg/Gr/Bar/Edge<s> (primaries add <p>St<s>). Returns the text colour for the caller's label arg.

<a id="AimT_UI_Col"></a>
### AimT_UI_Col

```
void AimT_UI_Col( var rui, string name, vector srgb, float a )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt.nut`
- Helpers shared with the other aim trainer menus

<a id="AimT_UI_DialogBind"></a>
### AimT_UI_DialogBind

```
void AimT_UI_DialogBind( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt.nut`
- Shared dialog (every aim trainer menu carries the same controls)

<a id="AimT_UI_DialogClose"></a>
### AimT_UI_DialogClose

```
void AimT_UI_DialogClose(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt.nut`

<a id="AimT_UI_DialogIsOpen"></a>
### AimT_UI_DialogIsOpen

```
bool AimT_UI_DialogIsOpen(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt.nut`

<a id="AimT_UI_DialogOpen"></a>
### AimT_UI_DialogOpen

```
void AimT_UI_DialogOpen( var menu, string kind, string title, string body, bool showEntry, string primary, string secondary, void functionref( string, int ) onChoose )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt.nut`

<a id="AimT_UI_DialogRender"></a>
### AimT_UI_DialogRender

```
void AimT_UI_DialogRender(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt.nut`

<a id="AimT_UI_DialogSetRows"></a>
### AimT_UI_DialogSetRows

```
void AimT_UI_DialogSetRows( array<string> ids, array<string> names, array<string> metas, array<vector> cols )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt.nut`

<a id="AimT_UI_DialogSetSearch"></a>
### AimT_UI_DialogSetSearch

```
void AimT_UI_DialogSetSearch( bool on )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt.nut`

<a id="AimT_UI_DiffColor"></a>
### AimT_UI_DiffColor

```
vector AimT_UI_DiffColor( int d )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt.nut`

<a id="AimT_UI_DiscColor"></a>
### AimT_UI_DiscColor

```
vector AimT_UI_DiscColor( string disc )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt.nut`

<a id="AimT_UI_Editor_OnPickList"></a>
### AimT_UI_Editor_OnPickList

```
void AimT_UI_Editor_OnPickList( array<string> lines )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt_editor.nut`

<a id="AimT_UI_Editor_OnReply"></a>
### AimT_UI_Editor_OnReply

```
void AimT_UI_Editor_OnReply( array<string> lines )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt_editor.nut`

<a id="AimT_UI_Editor_OnShare"></a>
### AimT_UI_Editor_OnShare

```
void AimT_UI_Editor_OnShare( string code )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt_editor.nut`

<a id="AimT_UI_Editor_OnSource"></a>
### AimT_UI_Editor_OnSource

```
void AimT_UI_Editor_OnSource( array<string> lines )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt_editor.nut`
- Text model

<a id="AimT_UI_Editor_Reopen"></a>
### AimT_UI_Editor_Reopen

```
void AimT_UI_Editor_Reopen(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt_editor.nut`

<a id="AimT_UI_Editor_TakeReturn"></a>
### AimT_UI_Editor_TakeReturn

```
bool AimT_UI_Editor_TakeReturn(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt_editor.nut`
- The main menu asks after a run whether a TEST IT run should land back here.

<a id="AimT_UI_EntryText"></a>
### AimT_UI_EntryText

```
string AimT_UI_EntryText( var entry, string empty, int maxChars )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt.nut`
- The RUI shows what an entry holds: the native entry text does not draw over these menus.

<a id="AimT_UI_Fit"></a>
### AimT_UI_Fit

```
string AimT_UI_Fit( string text, int maxChars )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt.nut`

<a id="AimT_UI_Hide"></a>
### AimT_UI_Hide

```
void AimT_UI_Hide( var rui, string prefix )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt.nut`

<a id="AimT_UI_HideTag"></a>
### AimT_UI_HideTag

```
void AimT_UI_HideTag( var rui, string p )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt.nut`

<a id="AimT_UI_InitArmoryMenu"></a>
### AimT_UI_InitArmoryMenu

```
void AimT_UI_InitArmoryMenu( var newMenuArg )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt_armory.nut`

<a id="AimT_UI_InitEditorMenu"></a>
### AimT_UI_InitEditorMenu

```
void AimT_UI_InitEditorMenu( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt_editor.nut`

<a id="AimT_UI_InitMenu"></a>
### AimT_UI_InitMenu

```
void AimT_UI_InitMenu( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt.nut`
- Init / open / close

<a id="AimT_UI_InitPauseMenu"></a>
### AimT_UI_InitPauseMenu

```
void AimT_UI_InitPauseMenu( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt_pause.nut`

<a id="AimT_UI_InitResultsMenu"></a>
### AimT_UI_InitResultsMenu

```
void AimT_UI_InitResultsMenu( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt_results.nut`

<a id="AimT_UI_KV"></a>
### AimT_UI_KV

```
table< string, string > AimT_UI_KV( array<string> lines )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt.nut`

<a id="AimT_UI_LegendName"></a>
### AimT_UI_LegendName

```
string AimT_UI_LegendName( string legendRef )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt_armory.nut`

<a id="AimT_UI_ModeTag"></a>
### AimT_UI_ModeTag

```
float AimT_UI_ModeTag( var rui, string p, float x, float cy, string text, vector col )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt.nut`
- Mode marker (coloured bar and word) at (x, cy). Returns its width.

<a id="AimT_UI_NewScenario"></a>
### AimT_UI_NewScenario

```
void AimT_UI_NewScenario(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt_editor.nut`

<a id="AimT_UI_OnChannel"></a>
### AimT_UI_OnChannel

```
void AimT_UI_OnChannel( int channel, string joined )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt.nut`

<a id="AimT_UI_OnLegendPicked"></a>
### AimT_UI_OnLegendPicked

```
void AimT_UI_OnLegendPicked( string ctx, string legendRef )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt_armory.nut`

<a id="AimT_UI_OnlineOk"></a>
### AimT_UI_OnlineOk

```
bool AimT_UI_OnlineOk( table< string, string > resp )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt.nut`

<a id="AimT_UI_OnlineQueue"></a>
### AimT_UI_OnlineQueue

```
void AimT_UI_OnlineQueue( bool submit, string payload, void functionref( table< string, string >, array< string > ) cb )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt.nut`
- Online boards: one request at a time through the client natives

<a id="AimT_UI_OnlineReason"></a>
### AimT_UI_OnlineReason

```
string AimT_UI_OnlineReason( table< string, string > resp )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt.nut`

<a id="AimT_UI_OnlineRow"></a>
### AimT_UI_OnlineRow

```
table< string, string > AimT_UI_OnlineRow( string payload )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt.nut`
- One flattened row: "field:value\|field:value".

<a id="AimT_UI_OnlineSubmitRun"></a>
### AimT_UI_OnlineSubmitRun

```
void AimT_UI_OnlineSubmitRun( string payload, string scenarioId, string scenario, void functionref( table< string, string >, array< string > ) cb )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt.nut`

<a id="AimT_UI_Open"></a>
### AimT_UI_Open

```
void AimT_UI_Open(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt.nut`

<a id="AimT_UI_OpenArmory"></a>
### AimT_UI_OpenArmory

```
void AimT_UI_OpenArmory( string heading, string weapon, array<string> mods, void functionref( string, array<string> ) onEquip )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt_armory.nut`

<a id="AimT_UI_OpenEditor"></a>
### AimT_UI_OpenEditor

```
void AimT_UI_OpenEditor( string id )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt_editor.nut`

<a id="AimT_UI_OpenLegendSelect"></a>
### AimT_UI_OpenLegendSelect

```
void AimT_UI_OpenLegendSelect( string ctx, void functionref( string ) onPicked )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt_armory.nut`
- Legend: the real character select, answered through the client VM

<a id="AimT_UI_OpenMenuAfterRun"></a>
### AimT_UI_OpenMenuAfterRun

```
void AimT_UI_OpenMenuAfterRun( int tab )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt.nut`

<a id="AimT_UI_Pause_IsRunActive"></a>
### AimT_UI_Pause_IsRunActive

```
bool AimT_UI_Pause_IsRunActive(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt_pause.nut`

<a id="AimT_UI_Pause_OnPickList"></a>
### AimT_UI_Pause_OnPickList

```
void AimT_UI_Pause_OnPickList( array<string> lines )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt_pause.nut`

<a id="AimT_UI_Pause_OnReply"></a>
### AimT_UI_Pause_OnReply

```
void AimT_UI_Pause_OnReply( array<string> lines )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt_pause.nut`

<a id="AimT_UI_Pause_OnRunInfo"></a>
### AimT_UI_Pause_OnRunInfo

```
void AimT_UI_Pause_OnRunInfo( array<string> lines )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt_pause.nut`
- Server state

<a id="AimT_UI_Pause_OnState"></a>
### AimT_UI_Pause_OnState

```
void AimT_UI_Pause_OnState( array<string> lines )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt_pause.nut`

<a id="AimT_UI_Pause_Open"></a>
### AimT_UI_Pause_Open

```
void AimT_UI_Pause_Open(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt_pause.nut`

<a id="AimT_UI_Pips"></a>
### AimT_UI_Pips

```
void AimT_UI_Pips( var rui, string p, float x, float cy, int level, vector col, bool show = true )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt.nut`
- Difficulty pips at (x, cy): the first `level` pips in col, the rest dim.

<a id="AimT_UI_Pt"></a>
### AimT_UI_Pt

```
vector AimT_UI_Pt( float x, float y )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt.nut`

<a id="AimT_UI_PutText"></a>
### AimT_UI_PutText

```
void AimT_UI_PutText( string text, string thenCommand )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt.nut`
- Sends text to the server's put buffer in base64 chunks, then the given command.

<a id="AimT_UI_Quad"></a>
### AimT_UI_Quad

```
void AimT_UI_Quad( var rui, string prefix, float x, float y, float w, float h )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt.nut`

<a id="AimT_UI_Results_OnLines"></a>
### AimT_UI_Results_OnLines

```
void AimT_UI_Results_OnLines( array<string> lines )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt_results.nut`

<a id="AimT_UI_Results_OnSettings"></a>
### AimT_UI_Results_OnSettings

```
void AimT_UI_Results_OnSettings(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt_results.nut`

<a id="AimT_UI_Seg"></a>
### AimT_UI_Seg

```
void AimT_UI_Seg( var rui, string prefix, float x0, float y0, float x1, float y1, float t )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt.nut`

<a id="AimT_UI_SetCatalog"></a>
### AimT_UI_SetCatalog

```
void AimT_UI_SetCatalog( string joined )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt.nut`
- Channel dispatch: the client forwards every pipe channel here

<a id="AimT_UI_SettingInt"></a>
### AimT_UI_SettingInt

```
int AimT_UI_SettingInt( string key, int fallback )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt.nut`

<a id="AimT_UI_Settings"></a>
### AimT_UI_Settings

```
table< string, float > AimT_UI_Settings(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt.nut`

<a id="AimT_UI_Tag"></a>
### AimT_UI_Tag

```
float AimT_UI_Tag( var rui, string p, float x, float cy, string text, vector dia, bool showDia, vector textCol, float lead = 0.0 )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt.nut`
- Outlined tag at (x, cy): optional diamond, then the text. Returns its width, 0 when hidden.

<a id="AimT_UI_WeaponName"></a>
### AimT_UI_WeaponName

```
string AimT_UI_WeaponName( string ref )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt.nut`

<a id="AimT_UI_Wrap"></a>
### AimT_UI_Wrap

```
string AimT_UI_Wrap( string text, int width, int maxLines )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_aimt.nut`

<a id="AimTrainer_UI_SyncDevMenuState"></a>
### AimTrainer_UI_SyncDevMenuState

```
void AimTrainer_UI_SyncDevMenuState( bool hit, bool shot, bool kill, bool dynStats, bool reconBars, int durationSec, bool straferGod, int strafeSpeedTenth, int dummyShield, int straferBody, int straferLegendIdx, bool highlight = true, bool straferFire = false, int straferAim = 50, int strafeTime = 38, bool fixedSpawn = false, bool strafing = true, bool straferHard = false, int preset = 0, int straferSlots = 0, int straferCrouch = 0 )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_dev.nut`

<a id="AllChallengesMenu_ActivateLastGroupButton"></a>
### AllChallengesMenu_ActivateLastGroupButton

```
void AllChallengesMenu_ActivateLastGroupButton(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_challenges.nut`

<a id="AllChallengesMenu_ForceClickSpecialEventButton"></a>
### AllChallengesMenu_ForceClickSpecialEventButton

```
void AllChallengesMenu_ForceClickSpecialEventButton( int timeSpanKind )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_challenges.nut`

<a id="AllChallengesMenu_GetLastGroupButton"></a>
### AllChallengesMenu_GetLastGroupButton

```
var AllChallengesMenu_GetLastGroupButton(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_challenges.nut`

<a id="AllChallengesMenu_SetLastGroupButton"></a>
### AllChallengesMenu_SetLastGroupButton

```
void AllChallengesMenu_SetLastGroupButton( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_challenges.nut`

<a id="AllChallengesMenu_UpdateCategories"></a>
### AllChallengesMenu_UpdateCategories

```
void AllChallengesMenu_UpdateCategories( bool ornull isShown )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_challenges.nut`

<a id="AmIPartyMember"></a>
### AmIPartyMember

```
bool AmIPartyMember(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_utility.gnut`

<a id="AnimateInSmallTabBar"></a>
### AnimateInSmallTabBar

```
void AnimateInSmallTabBar( TabData tabData )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="AnimateOutSmallTabBar"></a>
### AnimateOutSmallTabBar

```
void AnimateOutSmallTabBar( TabData tabData )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="AnimationsPanel_CreateTabs"></a>
### AnimationsPanel_CreateTabs

```
void AnimationsPanel_CreateTabs(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_character_animations.nut`

<a id="AnimationsPanel_DestroyTabs"></a>
### AnimationsPanel_DestroyTabs

```
void AnimationsPanel_DestroyTabs(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_character_animations.nut`

<a id="AnySettingsConVarChanged"></a>
### AnySettingsConVarChanged

```
bool AnySettingsConVarChanged( array<ConVarData> savedConVarData )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_settings.nut`

<a id="AppendUniqueString"></a>
### AppendUniqueString

```
void AppendUniqueString( array<string> values, string value )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_utility.gnut`

<a id="ApplyVideoSettingsButton_Activate"></a>
### ApplyVideoSettingsButton_Activate

```
void ApplyVideoSettingsButton_Activate( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_video.nut`

<a id="Arenas_PopulateAboutText"></a>
### Arenas_PopulateAboutText

```
array< featureTutorialTab > Arenas_PopulateAboutText(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/arenas_about.nut`

<a id="ArenasTestScoreBar"></a>
### ArenasTestScoreBar

```
void ArenasTestScoreBar( int startScore = 370, int endScore = 450 )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_arenas_ranked_info.nut`

<a id="AreVideoSettingsChanged"></a>
### AreVideoSettingsChanged

```
bool AreVideoSettingsChanged(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_video.nut`

<a id="Armed_And_Dangerous_PopulateAboutText"></a>
### Armed_And_Dangerous_PopulateAboutText

```
array< featureTutorialTab > Armed_And_Dangerous_PopulateAboutText(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/armed_and_dangerous_about.nut`

<a id="ArtifactsInspectMenu_AttemptOpenWithOffer"></a>
### ArtifactsInspectMenu_AttemptOpenWithOffer

```
void ArtifactsInspectMenu_AttemptOpenWithOffer( GRXScriptOffer offer )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_artifacts_inspect.nut`

<a id="ArtifactsInspectUIData"></a>
### ArtifactsInspectUIData

```
struct ArtifactsInspectUIData
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/menu_artifacts_inspect.nut`

```
var currencyInfo
var purchaseButton
var disclaimerInfo
var descriptionInfo
var previousItemGrid
```

<a id="AttachmentStatData_GetAttachmentStatDataForAttachment_NoWeapon"></a>
### AttachmentStatData_GetAttachmentStatDataForAttachment_NoWeapon

```
array<AttachmentStatData> AttachmentStatData_GetAttachmentStatDataForAttachment_NoWeapon( LootData attachmentData )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/sh_weapon_stat_utility.nut`

<a id="AttachmentStatData_GetExtraStatForAttachment"></a>
### AttachmentStatData_GetExtraStatForAttachment

```
AttachmentStatData AttachmentStatData_GetExtraStatForAttachment( LootData attachmentData )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/sh_weapon_stat_utility.nut`

<a id="AttachmentStatData_GetExtraStatForAttachmentRef"></a>
### AttachmentStatData_GetExtraStatForAttachmentRef

```
AttachmentStatData AttachmentStatData_GetExtraStatForAttachmentRef( string attachmentRef )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/sh_weapon_stat_utility.nut`

<a id="AttachmentStatData_GetExtraStatForWeapon"></a>
### AttachmentStatData_GetExtraStatForWeapon

```
AttachmentStatData AttachmentStatData_GetExtraStatForWeapon( entity weapon )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/sh_weapon_stat_utility.nut`

<a id="AttemptLaunch"></a>
### AttemptLaunch

```
void AttemptLaunch(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_main.nut`

<a id="AttemptReconnect"></a>
### AttemptReconnect

```
void AttemptReconnect(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="BATTLEPASS_MODEL_ROTATE_SPEED"></a>
### BATTLEPASS_MODEL_ROTATE_SPEED

```
const float BATTLEPASS_MODEL_ROTATE_SPEED = 15.0
```
- kind script; VM CLIENT; family ui; const; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="BattlePass_OpenBoostedBreakdown"></a>
### BattlePass_OpenBoostedBreakdown

```
void BattlePass_OpenBoostedBreakdown( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="BattlePass_PopulateGenericItemButton"></a>
### BattlePass_PopulateGenericItemButton

```
void BattlePass_PopulateGenericItemButton( BattlePassReward bpReward, var rewardButton, bool isOwned = false )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="BattlePass_PopulateRewardButton"></a>
### BattlePass_PopulateRewardButton

```
void BattlePass_PopulateRewardButton( BattlePassReward bpReward, var rewardButton, bool isOwned, bool canUseTallButton, var ruiOverride = null, bool showWeaponRender = false )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="BattlePass_Purchase"></a>
### BattlePass_Purchase

```
void BattlePass_Purchase( var button, int startQuantity )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="BattlePass_PurchaseButton_OnActivate"></a>
### BattlePass_PurchaseButton_OnActivate

```
void BattlePass_PurchaseButton_OnActivate( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="BattlePass_SetRewardButtonIconSettings"></a>
### BattlePass_SetRewardButtonIconSettings

```
void BattlePass_SetRewardButtonIconSettings( ItemFlavor flav, var btnRui, var rewardButton, bool canUseTallButton, bool showWeaponRender = false )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="BattlePass_SetUnlockedString"></a>
### BattlePass_SetUnlockedString

```
string BattlePass_SetUnlockedString( var button, int level )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="Battlepass_ShouldShowLow"></a>
### Battlepass_ShouldShowLow

```
bool Battlepass_ShouldShowLow( ItemFlavor flav )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="BattlePassLightsOff"></a>
### BattlePassLightsOff

```
void BattlePassLightsOff(  )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="BattlePassLightsOn"></a>
### BattlePassLightsOn

```
void BattlePassLightsOn(  )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="BeastWithIn_20_0_The_Hunt_PopulateAboutText"></a>
### BeastWithIn_20_0_The_Hunt_PopulateAboutText

```
array< featureTutorialTab > BeastWithIn_20_0_The_Hunt_PopulateAboutText(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/beast_with_in_20_0_the_hunt_about.nut`

<a id="BigTDM_PopulateAboutText"></a>
### BigTDM_PopulateAboutText

```
array< featureTutorialTab > BigTDM_PopulateAboutText(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/mode_TDM_about.nut`

<a id="BotPlayground_PopulateAboutText"></a>
### BotPlayground_PopulateAboutText

```
array< featureTutorialTab > BotPlayground_PopulateAboutText(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/botplayground_about.nut`

<a id="bpPresaleOfferData"></a>
### bpPresaleOfferData

```
struct bpPresaleOfferData
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/lobby_panel_store.nut`

```
TabDef ornull offerTab = null
GRXScriptOffer ornull basicOffer = null
GRXScriptOffer ornull bundleOffer = null
```

<a id="Bridge_BuildConnectAddress"></a>
### Bridge_BuildConnectAddress

```
string Bridge_BuildConnectAddress( string host, string port )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/bridge_lobby.nut`
- Build host:port for bridge_connect. If host already has a single :port, port is ignored.

<a id="Bridge_ConnectToDedi"></a>
### Bridge_ConnectToDedi

```
void Bridge_ConnectToDedi(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/bridge_lobby.nut`

<a id="Bridge_GetConnectHost"></a>
### Bridge_GetConnectHost

```
string Bridge_GetConnectHost(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/bridge_lobby.nut`

<a id="Bridge_GetConnectKey"></a>
### Bridge_GetConnectKey

```
string Bridge_GetConnectKey(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/bridge_lobby.nut`

<a id="Bridge_IsIdentityReady"></a>
### Bridge_IsIdentityReady

```
bool Bridge_IsIdentityReady(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/bridge_lobby.nut`
- A server verifies the account before it lets anyone in, and the proof is issued a moment after launch. Offering an action that cannot succeed yet is the thing worth avoiding, so the menu waits on this rather than letting a connect fail.

<a id="Bridge_IsOfflineLaunch"></a>
### Bridge_IsOfflineLaunch

```
bool Bridge_IsOfflineLaunch(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/bridge_lobby.nut`

<a id="Bridge_LeaveMatchToLobby"></a>
### Bridge_LeaveMatchToLobby

```
void Bridge_LeaveMatchToLobby(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/bridge_lobby.nut`
- No listen-server lobby on the bridge -- leave is a client disconnect.

<a id="Bridge_MainMenuContinue"></a>
### Bridge_MainMenuContinue

```
void Bridge_MainMenuContinue(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/bridge_lobby.nut`

<a id="Bridge_MaybeShowFirstTimeEULA"></a>
### Bridge_MaybeShowFirstTimeEULA

```
void Bridge_MaybeShowFirstTimeEULA(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_eula_dialog.nut`

<a id="Bridge_SetAuthMessage"></a>
### Bridge_SetAuthMessage

```
void Bridge_SetAuthMessage( string message )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_mainmenu.nut`

<a id="Bridge_SetConnectKey"></a>
### Bridge_SetConnectKey

```
void Bridge_SetConnectKey( string key )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/bridge_lobby.nut`

<a id="Bridge_SetConnectTarget"></a>
### Bridge_SetConnectTarget

```
void Bridge_SetConnectTarget( string target )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/bridge_lobby.nut`
- host, host:port, or empty (default [address]:37015).

<a id="Bridge_ShowOfflineJoinError"></a>
### Bridge_ShowOfflineJoinError

```
void Bridge_ShowOfflineJoinError(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/bridge_lobby.nut`

<a id="BubbleDialogue"></a>
### BubbleDialogue

```
struct BubbleDialogue
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/menu_comic_reader.nut`

```
string dialogue
float offsetX
float offsetY
int width
int height
int bubbleType
bool hideTail
float placementFrac
float tailScale = 1.0
```

<a id="BuildSortedTrackerArtList"></a>
### BuildSortedTrackerArtList

```
void BuildSortedTrackerArtList( array<ItemFlavor> trackerArtFlavors )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_banner_trackers_v2.nut`

<a id="ButtonClass_AddMenu"></a>
### ButtonClass_AddMenu

```
void ButtonClass_AddMenu( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="ButtonsSetSelected"></a>
### ButtonsSetSelected

```
void ButtonsSetSelected( array<var> buttons, bool selected )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menu_utility.nut`

<a id="CAFE_CONTENT_CHARACTER"></a>
### CAFE_CONTENT_CHARACTER

```
const string CAFE_CONTENT_CHARACTER = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/ui_cafe_content.nut`

<a id="CAFE_CONTENT_GATE_CHEATS"></a>
### CAFE_CONTENT_GATE_CHEATS

```
const string CAFE_CONTENT_GATE_CHEATS = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/ui_cafe_content.nut`

<a id="CAFE_CONTENT_GATE_MODWEAPONS"></a>
### CAFE_CONTENT_GATE_MODWEAPONS

```
const string CAFE_CONTENT_GATE_MODWEAPONS = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/ui_cafe_content.nut`

<a id="CAFE_CONTENT_HEIRLOOM"></a>
### CAFE_CONTENT_HEIRLOOM

```
const string CAFE_CONTENT_HEIRLOOM = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/ui_cafe_content.nut`

<a id="CAFE_CONTENT_VEHICLE"></a>
### CAFE_CONTENT_VEHICLE

```
const string CAFE_CONTENT_VEHICLE = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/ui_cafe_content.nut`

<a id="CAFE_CONTENT_WEAPON"></a>
### CAFE_CONTENT_WEAPON

```
const string CAFE_CONTENT_WEAPON = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/ui_cafe_content.nut`

<a id="CafeContent_Add"></a>
### CafeContent_Add

```
void CafeContent_Add( CafeContentItem item )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_cafe_content.nut`

<a id="CafeContent_GetAll"></a>
### CafeContent_GetAll

```
array<CafeContentItem> CafeContent_GetAll(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_cafe_content.nut`

<a id="CafeContent_LastWord"></a>
### CafeContent_LastWord

```
string CafeContent_LastWord( string command )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_cafe_content.nut`
- "cafefps_doomslayer_body on" -> "on"

<a id="CafeContent_SanitizeValue"></a>
### CafeContent_SanitizeValue

```
string CafeContent_SanitizeValue( string value )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_cafe_content.nut`
- Command arguments only ever carry these characters, so a value cannot chain a second command.

<a id="CafeContent_TakeOffBody"></a>
### CafeContent_TakeOffBody

```
void CafeContent_TakeOffBody( CafeContentItem item )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_cafe_content.nut`

<a id="CafeContent_WearBody"></a>
### CafeContent_WearBody

```
void CafeContent_WearBody( CafeContentItem item, string value )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_cafe_content.nut`
- A body with a ConVar is worn through it: the mod's client script sends the value on, it is saved, and the tab reads it back. A server command alone would leave the setting on the old body.

<a id="CafeContentItem"></a>
### CafeContentItem

```
struct CafeContentItem
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/ui_cafe_content.nut`

```
string kind
string id
string name
string desc
string command
string removeCommand
string optionTitle
array<string> optionLabels
array<string> optionValues
array<string> optionModels
array<int> optionSkins
string model
int skin = 0
vector mins
vector maxs
string gate
string equippedConVar
string source
```

<a id="CafeMod_UI_ItemsState"></a>
### CafeMod_UI_ItemsState

```
void CafeMod_UI_ItemsState( int profileIndex, int physicsOn )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_dev.nut`

<a id="CafeMod_UI_SyncState"></a>
### CafeMod_UI_SyncState

```
void CafeMod_UI_SyncState( int bitfield )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_dev.nut`

<a id="Callback_BotRoyaleSetting_SetIndex"></a>
### Callback_BotRoyaleSetting_SetIndex

```
void Callback_BotRoyaleSetting_SetIndex( int index )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_bot_royale_settings_general.nut`

<a id="CallDLCStoreCallback_Safe"></a>
### CallDLCStoreCallback_Safe

```
void CallDLCStoreCallback_Safe(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_store.nut`

<a id="CanAutoRetryConnect"></a>
### CanAutoRetryConnect

```
bool CanAutoRetryConnect(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_main.nut`

<a id="CancelMatchSearch"></a>
### CancelMatchSearch

```
void CancelMatchSearch(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_dialog.nut`

<a id="CancelRestartingMatchmaking"></a>
### CancelRestartingMatchmaking

```
void CancelRestartingMatchmaking(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_dialog.nut`

<a id="CanInvite"></a>
### CanInvite

```
bool CanInvite(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_utility.gnut`

<a id="CanOpenPrivateMatchGameStatusMenu"></a>
### CanOpenPrivateMatchGameStatusMenu

```
bool CanOpenPrivateMatchGameStatusMenu(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_gamestatus_private_match.nut`

<a id="CanOpenWalletModal"></a>
### CanOpenWalletModal

```
bool CanOpenWalletModal(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_store.nut`

<a id="CanPlayerAffordWithEscrow"></a>
### CanPlayerAffordWithEscrow

```
bool CanPlayerAffordWithEscrow( GRXScriptOffer offer )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_store_inspect.nut`

<a id="CanReportUser"></a>
### CanReportUser

```
bool CanReportUser(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_social.nut`

<a id="CanSendEADPFriendRequest"></a>
### CanSendEADPFriendRequest

```
bool CanSendEADPFriendRequest(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_social.nut`

<a id="CasualTrios_PopulateAboutText"></a>
### CasualTrios_PopulateAboutText

```
array< featureTutorialTab > CasualTrios_PopulateAboutText(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/casual_trios_about.nut`

<a id="CategoryWeaponPanel_GetActivePanel"></a>
### CategoryWeaponPanel_GetActivePanel

```
var CategoryWeaponPanel_GetActivePanel(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_category_weapon.nut`

<a id="CategoryWeaponPanel_GetActiveWeapon"></a>
### CategoryWeaponPanel_GetActiveWeapon

```
ItemFlavor ornull CategoryWeaponPanel_GetActiveWeapon(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_category_weapon.nut`

<a id="CategoryWeaponPanel_GetWeapon"></a>
### CategoryWeaponPanel_GetWeapon

```
ItemFlavor ornull CategoryWeaponPanel_GetWeapon( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_category_weapon.nut`

<a id="CategoryWeaponPanel_SetWeapon"></a>
### CategoryWeaponPanel_SetWeapon

```
void CategoryWeaponPanel_SetWeapon( var panel, ItemFlavor ornull weaponFlavOrNull )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_category_weapon.nut`

<a id="CENTER"></a>
### CENTER

```
const int CENTER = 2
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/ui_vscript.gnut`

<a id="ChangeToThisMenu"></a>
### ChangeToThisMenu

```
void ChangeToThisMenu( void functionref() menuFunc )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_dev.nut`

<a id="CHAR_SELECT_MENU_MAX_WIDTH"></a>
### CHAR_SELECT_MENU_MAX_WIDTH

```
const int CHAR_SELECT_MENU_MAX_WIDTH = 2600
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/menu_lobby.nut`

<a id="CharacterAbilitiesPanel_SetAbilityVisibility"></a>
### CharacterAbilitiesPanel_SetAbilityVisibility

```
void CharacterAbilitiesPanel_SetAbilityVisibility( bool showPassive, bool showTactical, bool showUltimate )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_character_abilities.nut`

<a id="CharacterAbilitiesPanel_SetSelectedPassiveAbility"></a>
### CharacterAbilitiesPanel_SetSelectedPassiveAbility

```
void CharacterAbilitiesPanel_SetSelectedPassiveAbility( asset passiveAsset )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_character_abilities.nut`

<a id="CharacterCardsPanel_CreateTabs"></a>
### CharacterCardsPanel_CreateTabs

```
void CharacterCardsPanel_CreateTabs(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_character_banners_v2.nut`

<a id="CharacterCardsPanel_DestroyTabs"></a>
### CharacterCardsPanel_DestroyTabs

```
void CharacterCardsPanel_DestroyTabs(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_character_banners_v2.nut`

<a id="CharacterEmotesPanel_SetHintSub"></a>
### CharacterEmotesPanel_SetHintSub

```
void CharacterEmotesPanel_SetHintSub( string hintSub, bool isSkydive = false )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_character_emotes.nut`

<a id="CheckAndShowLanguageDLCDialog"></a>
### CheckAndShowLanguageDLCDialog

```
void CheckAndShowLanguageDLCDialog(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/language_packs.nut`

<a id="ClearActiveLobbyPopup"></a>
### ClearActiveLobbyPopup

```
void ClearActiveLobbyPopup(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_lobby.nut`

<a id="ClearBattlePassItem"></a>
### ClearBattlePassItem

```
void ClearBattlePassItem(  )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="ClearMenuBlur"></a>
### ClearMenuBlur

```
void ClearMenuBlur( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="ClearMenuFooterOptions"></a>
### ClearMenuFooterOptions

```
void ClearMenuFooterOptions( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_footer.nut`

<a id="ClearPanelFooterOptions"></a>
### ClearPanelFooterOptions

```
void ClearPanelFooterOptions( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_footer.nut`

<a id="ClearTabs"></a>
### ClearTabs

```
void ClearTabs( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="ClearWaypointDataForUI"></a>
### ClearWaypointDataForUI

```
void ClearWaypointDataForUI( int waypointEHI )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_control_respawn_menu.nut`

<a id="ClientCallback_SetStartTimeForRui"></a>
### ClientCallback_SetStartTimeForRui

```
void ClientCallback_SetStartTimeForRui( var elem, float delay )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_squad.nut`

<a id="ClientCallback_SetTempBoolMouseDragAllowed"></a>
### ClientCallback_SetTempBoolMouseDragAllowed

```
void ClientCallback_SetTempBoolMouseDragAllowed( bool allowed )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_survival_quick_inventory_v2.nut`

<a id="ClientCallback_SetTempButtonIcon"></a>
### ClientCallback_SetTempButtonIcon

```
void ClientCallback_SetTempButtonIcon( asset icon )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_survival_quick_inventory_v2.nut`

<a id="ClientCallback_SetTempButtonRef"></a>
### ClientCallback_SetTempButtonRef

```
void ClientCallback_SetTempButtonRef( string ref )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_survival_quick_inventory_v2.nut`

<a id="ClientCallback_StartEquipmentExtendedUse"></a>
### ClientCallback_StartEquipmentExtendedUse

```
void ClientCallback_StartEquipmentExtendedUse( var button, float duration, int actionType, bool shouldStartExtendedUse, bool hasSling, int reasonToNotStartExtendedUse )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_survival_quick_inventory_v2.nut`

<a id="ClientCallback_UpdatePlayerOverlayButton"></a>
### ClientCallback_UpdatePlayerOverlayButton

```
void ClientCallback_UpdatePlayerOverlayButton( var panel, var overlayButton, string name, string uid, string hardware, string eaid, string unspoofedUid, int buttonIndex )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_squad.nut`

<a id="ClientCodeCallback_OnRpakDownloadComplete"></a>
### ClientCodeCallback_OnRpakDownloadComplete

```
void ClientCodeCallback_OnRpakDownloadComplete(  )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/image_pak_load.nut`

<a id="ClientCodeCallback_OnRpakDownloadFailed"></a>
### ClientCodeCallback_OnRpakDownloadFailed

```
void ClientCodeCallback_OnRpakDownloadFailed( string rpakName )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/image_pak_load.nut`

<a id="ClientCodeCallback_SpectatorGetOrderedTarget"></a>
### ClientCodeCallback_SpectatorGetOrderedTarget

```
int ClientCodeCallback_SpectatorGetOrderedTarget( int targetIndex, int teamIndex )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/menu_gamestatus_private_match.nut`

<a id="ClientToUI_Arenas_CloseBuyMenu"></a>
### ClientToUI_Arenas_CloseBuyMenu

```
void ClientToUI_Arenas_CloseBuyMenu(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_arenas_buy.nut`

<a id="ClientToUI_Arenas_ClosePostRoundSummary"></a>
### ClientToUI_Arenas_ClosePostRoundSummary

```
void ClientToUI_Arenas_ClosePostRoundSummary(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_arenas_post_round_summary.nut`

<a id="ClientToUI_Arenas_CloseSelectOpticDialog"></a>
### ClientToUI_Arenas_CloseSelectOpticDialog

```
void ClientToUI_Arenas_CloseSelectOpticDialog(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/arenas_select_optic.nut`

<a id="ClientToUI_Arenas_OpenBuyMenu"></a>
### ClientToUI_Arenas_OpenBuyMenu

```
void ClientToUI_Arenas_OpenBuyMenu( bool playIntroTransition )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_arenas_buy.nut`

<a id="ClientToUI_Arenas_OpenPostRoundSummary"></a>
### ClientToUI_Arenas_OpenPostRoundSummary

```
void ClientToUI_Arenas_OpenPostRoundSummary(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_arenas_post_round_summary.nut`

<a id="ClientToUI_Arenas_OpenSelectOpticDialog"></a>
### ClientToUI_Arenas_OpenSelectOpticDialog

```
void ClientToUI_Arenas_OpenSelectOpticDialog( int currentOpticIndex, int totalOptics )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/arenas_select_optic.nut`

<a id="ClientToUI_Arenas_PopulatePostRoundSummary"></a>
### ClientToUI_Arenas_PopulatePostRoundSummary

```
void ClientToUI_Arenas_PopulatePostRoundSummary( int roundNum, int leftTeamScore, int rightTeamScore, bool won, int numTies )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_arenas_post_round_summary.nut`

<a id="ClientToUI_Arenas_RefreshBuyMenu"></a>
### ClientToUI_Arenas_RefreshBuyMenu

```
void ClientToUI_Arenas_RefreshBuyMenu(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_arenas_buy.nut`

<a id="ClientToUI_Arenas_SetRoundNumber"></a>
### ClientToUI_Arenas_SetRoundNumber

```
void ClientToUI_Arenas_SetRoundNumber( int roundNum )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_arenas_buy.nut`

<a id="ClientToUI_Arenas_SetShowDeathRecapFooter"></a>
### ClientToUI_Arenas_SetShowDeathRecapFooter

```
void ClientToUI_Arenas_SetShowDeathRecapFooter( bool showDeathRecap )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_arenas_buy.nut`

<a id="ClientToUI_Arenas_UpdateAirdropPreview"></a>
### ClientToUI_Arenas_UpdateAirdropPreview

```
void ClientToUI_Arenas_UpdateAirdropPreview( int contentsID0, int contentsID1, int contentsID2 )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_arenas_buy.nut`

<a id="ClientToUI_InviteToPlayByEAID"></a>
### ClientToUI_InviteToPlayByEAID

```
void ClientToUI_InviteToPlayByEAID( string eaid )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_social.nut`

<a id="ClientToUI_LoadoutSelectionOptics_CloseSelectOpticDialog"></a>
### ClientToUI_LoadoutSelectionOptics_CloseSelectOpticDialog

```
void ClientToUI_LoadoutSelectionOptics_CloseSelectOpticDialog(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/loadoutselection_select_optic.nut`

<a id="ClientToUI_LoadoutSelectionOptics_OpenSelectOpticDialog"></a>
### ClientToUI_LoadoutSelectionOptics_OpenSelectOpticDialog

```
void ClientToUI_LoadoutSelectionOptics_OpenSelectOpticDialog( int loadoutIndex )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/loadoutselection_select_optic.nut`

<a id="ClientToUI_OpenCharacterSkillsDialog"></a>
### ClientToUI_OpenCharacterSkillsDialog

```
void ClientToUI_OpenCharacterSkillsDialog( int characterGUID )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/character_skills.nut`

<a id="ClientToUI_PartyMemberJoinedOrLeft"></a>
### ClientToUI_PartyMemberJoinedOrLeft

```
void ClientToUI_PartyMemberJoinedOrLeft( string leftSpotUID, string leftSpotEAID, string leftSpotHardware, string leftSpotUnspoofedUID, string leftSpotName, bool leftSpotInMatch, string rightSpotUID, string rightSpotEAID, string rightSpotHardware, string rightSpotUnspoofedUID, string rightSpotName, bool rightSpotInMatch, string fourthSpotUID, string fourthSpotEAID, string fourthSpotHardware, string fourthSpotUnspoofedUID, string fourthSpotName, bool fourthSpotInMatch )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="ClientToUI_RestrictedLootConfirmDialog_Open"></a>
### ClientToUI_RestrictedLootConfirmDialog_Open

```
void ClientToUI_RestrictedLootConfirmDialog_Open( bool isBlackMarketOwner, int restrictedLootType )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/survival_ground_list.nut`

<a id="ClientToUI_SetCommsMenuOpen"></a>
### ClientToUI_SetCommsMenuOpen

```
void ClientToUI_SetCommsMenuOpen( bool state )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="ClientToUi_SetFakeMenuState"></a>
### ClientToUi_SetFakeMenuState

```
void ClientToUi_SetFakeMenuState( int fakeMenuState, string menuName )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="ClientToUi_SetGrenadeGridVisibility"></a>
### ClientToUi_SetGrenadeGridVisibility

```
void ClientToUi_SetGrenadeGridVisibility( bool visible )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_survival_quick_inventory_v2.nut`

<a id="ClientToUI_ShowReportPlayerDialog"></a>
### ClientToUI_ShowReportPlayerDialog

```
void ClientToUI_ShowReportPlayerDialog( string playerName, string playerHardware, string playerUID, string eaid, string friendlyOrEnemy )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/report_player.nut`

<a id="ClientToUI_SurvivalGroundList_CloseQuickSwap"></a>
### ClientToUI_SurvivalGroundList_CloseQuickSwap

```
void ClientToUI_SurvivalGroundList_CloseQuickSwap( var itemButton )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/survival_ground_list.nut`

<a id="ClientToUI_SurvivalGroundList_OpenQuickSwap"></a>
### ClientToUI_SurvivalGroundList_OpenQuickSwap

```
void ClientToUI_SurvivalGroundList_OpenQuickSwap( var itemButton )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/survival_ground_list.nut`

<a id="ClientToUI_SurvivalGroundList_RefreshQuickSwap"></a>
### ClientToUI_SurvivalGroundList_RefreshQuickSwap

```
void ClientToUI_SurvivalGroundList_RefreshQuickSwap(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/survival_ground_list.nut`

<a id="ClientToUI_SurvivalQuickInventory_MarkInventoryButtonPinged"></a>
### ClientToUI_SurvivalQuickInventory_MarkInventoryButtonPinged

```
void ClientToUI_SurvivalQuickInventory_MarkInventoryButtonPinged( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_survival_quick_inventory_v2.nut`

<a id="ClientToUI_SurvivalQuickInventory_MarkInventoryButtonUsed"></a>
### ClientToUI_SurvivalQuickInventory_MarkInventoryButtonUsed

```
void ClientToUI_SurvivalQuickInventory_MarkInventoryButtonUsed( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_survival_quick_inventory_v2.nut`

<a id="ClientToUI_Tooltip_Clear"></a>
### ClientToUI_Tooltip_Clear

```
void ClientToUI_Tooltip_Clear( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/sh_tooltips.nut`

<a id="ClientToUI_Tooltip_MarkForClientUpdate"></a>
### ClientToUI_Tooltip_MarkForClientUpdate

```
void ClientToUI_Tooltip_MarkForClientUpdate( var button, int style )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/sh_tooltips.nut`

<a id="ClientToUI_UpdateInventoryDpadTooltip"></a>
### ClientToUI_UpdateInventoryDpadTooltip

```
void ClientToUI_UpdateInventoryDpadTooltip( string itemName, string mainUsePrompt = "", string altUsePrompt = "", string pingPrompt = "", string specialPrompt = "", string primarySwapPrompt = "", string character1UsePrompt = "", string character2UsePrompt = "" )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_survival_quick_inventory_v2.nut`

<a id="ClientToUI_UpdateInventoryUltimateTooltip"></a>
### ClientToUI_UpdateInventoryUltimateTooltip

```
void ClientToUI_UpdateInventoryUltimateTooltip( var button, string ultName )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_survival_quick_inventory_v2.nut`

<a id="ClImagePakLoadInit"></a>
### ClImagePakLoadInit

```
void ClImagePakLoadInit(  )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/image_pak_load.nut`

<a id="ClInitComicReaderMenu"></a>
### ClInitComicReaderMenu

```
void ClInitComicReaderMenu(  )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/menu_comic_reader.nut`

<a id="ClLoadingHints_Init"></a>
### ClLoadingHints_Init

```
void ClLoadingHints_Init(  )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/sh_loadingscreen_hints.nut`

<a id="ClLoadscreensInit"></a>
### ClLoadscreensInit

```
void ClLoadscreensInit(  )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/panel_loadscreens.nut`

<a id="CloseActiveMenu"></a>
### CloseActiveMenu

```
void CloseActiveMenu( bool openStackMenu = true )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="CloseActiveMenuNoDialogFlow"></a>
### CloseActiveMenuNoDialogFlow

```
void CloseActiveMenuNoDialogFlow(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="CloseActiveMenuNoParms"></a>
### CloseActiveMenuNoParms

```
void CloseActiveMenuNoParms(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="CloseActiveMenuToImmediateBackStackMenu"></a>
### CloseActiveMenuToImmediateBackStackMenu

```
bool CloseActiveMenuToImmediateBackStackMenu( var targetMenu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="CloseAllDialogs"></a>
### CloseAllDialogs

```
void CloseAllDialogs(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="CloseAllMenus"></a>
### CloseAllMenus

```
void CloseAllMenus(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="CloseAllToTargetMenu"></a>
### CloseAllToTargetMenu

```
void CloseAllToTargetMenu( var targetMenu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="CloseCompactUIRankedInfoMorePage"></a>
### CloseCompactUIRankedInfoMorePage

```
void CloseCompactUIRankedInfoMorePage(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_ranked_info_more.nut`

<a id="CloseMatchLeaderboard"></a>
### CloseMatchLeaderboard

```
void CloseMatchLeaderboard(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/FlowstateLeaderboard/leaderboard.nut`

<a id="CloseOverlay"></a>
### CloseOverlay

```
void CloseOverlay( var overlay )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="ClosePostGameBattlePassMenu"></a>
### ClosePostGameBattlePassMenu

```
void ClosePostGameBattlePassMenu(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_post_game_battlepass.nut`

<a id="ClosePostGameMenu"></a>
### ClosePostGameMenu

```
void ClosePostGameMenu( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_postgame.nut`

<a id="ClosePostGameWeaponTrialCelebrationsMenu"></a>
### ClosePostGameWeaponTrialCelebrationsMenu

```
void ClosePostGameWeaponTrialCelebrationsMenu( var unused )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_postgame_weapon_trial_celebrations.nut`

<a id="ClosePrivateMatchGameStatusMenu"></a>
### ClosePrivateMatchGameStatusMenu

```
void ClosePrivateMatchGameStatusMenu( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_gamestatus_private_match.nut`

<a id="ClosePrivateMatchPostGameMenu"></a>
### ClosePrivateMatchPostGameMenu

```
void ClosePrivateMatchPostGameMenu( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_postgame_private_match.nut`

<a id="ClosePrivateMatchSpectCharSelectMenu"></a>
### ClosePrivateMatchSpectCharSelectMenu

```
void ClosePrivateMatchSpectCharSelectMenu(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_private_match_spec_char_select.nut`

<a id="CloseProgressionTray"></a>
### CloseProgressionTray

```
void CloseProgressionTray(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/progression_tray.nut`

<a id="CloseSurvivalInventoryMenu"></a>
### CloseSurvivalInventoryMenu

```
void CloseSurvivalInventoryMenu(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_survival_inventory.nut`

<a id="CLTrainingModal_Init"></a>
### CLTrainingModal_Init

```
void CLTrainingModal_Init(  )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/training_modals_ui_manager.nut`

<a id="CollectionEventAboutPage_Init"></a>
### CollectionEventAboutPage_Init

```
void CollectionEventAboutPage_Init( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_collection_event_about.nut`

<a id="CombatRange_PopulateAboutText"></a>
### CombatRange_PopulateAboutText

```
array< featureTutorialTab > CombatRange_PopulateAboutText(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/combatrange_about.nut`

<a id="ComicPanel"></a>
### ComicPanel

```
struct ComicPanel
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/menu_comic_reader.nut`

```
asset panelImage
int imageWidth
int imageHeight
float offsetX
float offsetY
array<BubbleDialogue> bubbleDialogueArray
bool isTitle
int groupId
int borderWidth
int borderHeight
float borderOffsetX
float borderOffsetY
struct
} sounds
int pageID = -1
int panelID = -1
```

<a id="ComicReaderMenu_OpenTo"></a>
### ComicReaderMenu_OpenTo

```
void ComicReaderMenu_OpenTo( array<asset> dtAssetArray, int startPageIndex, int panelIndex = 0, bool complete = false )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_comic_reader.nut`

<a id="ConfirmDialogData"></a>
### ConfirmDialogData

```
struct ConfirmDialogData
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/ui_vscript.gnut`

```
string headerText = " "
string messageText = " "
array<string> okText = [" ", " "]
array<string> yesText = [" ", " "]
array<string> noText = [" ", " "]
asset contextImage = $""
asset descImage = $""
int contentHeight = 480
float timerEndTime = -1.0
void functionref( int ) resultCallback
int dialogType
var __menu
bool extendedUseYes = false
float timePenaltyWarning = 0.0
float dialogConfirmDelay = -1.0
string onOpenAudio = ""
float msgTextVerticalOffset = 0.0
```

<a id="ConfirmKickPlayerDialogue"></a>
### ConfirmKickPlayerDialogue

```
void ConfirmKickPlayerDialogue( string playerName )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_private_match_team_rosters.nut`

<a id="ConfirmLeaveMatchDialog_Open"></a>
### ConfirmLeaveMatchDialog_Open

```
void ConfirmLeaveMatchDialog_Open(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/confirm_leave_match.nut`

<a id="ConfirmLeaveMatchDialog_SetPlayerBannerCanBeCrafted"></a>
### ConfirmLeaveMatchDialog_SetPlayerBannerCanBeCrafted

```
void ConfirmLeaveMatchDialog_SetPlayerBannerCanBeCrafted( bool bannerCanBeCrafted, bool enableExtendedUseLeaveForCraftableBanners, bool playerIsAlive )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/confirm_leave_match.nut`

<a id="ConfirmLeaveMatchDialog_SetPlayerCanBeRespawned"></a>
### ConfirmLeaveMatchDialog_SetPlayerCanBeRespawned

```
void ConfirmLeaveMatchDialog_SetPlayerCanBeRespawned( bool playerCanBeRespawned, bool penaltyMayBeActive, int penaltyLength )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/confirm_leave_match.nut`

<a id="ConsumableStickersPanel_GetCurrentConsumable"></a>
### ConsumableStickersPanel_GetCurrentConsumable

```
int ConsumableStickersPanel_GetCurrentConsumable(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_consumable_stickers.nut`

<a id="ConsumableStickersPanel_SetConsumable"></a>
### ConsumableStickersPanel_SetConsumable

```
void ConsumableStickersPanel_SetConsumable( var panel, int consumable )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_consumable_stickers.nut`

<a id="ContentScaledX"></a>
### ContentScaledX

```
float ContentScaledX( int val )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_utility.gnut`

<a id="ContentScaledXAsInt"></a>
### ContentScaledXAsInt

```
int ContentScaledXAsInt( int val )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_utility.gnut`

<a id="ContentScaledY"></a>
### ContentScaledY

```
float ContentScaledY( int val )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_utility.gnut`

<a id="ContentScaledYAsInt"></a>
### ContentScaledYAsInt

```
int ContentScaledYAsInt( int val )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_utility.gnut`

<a id="Control_RemoveAllButtonSpawnIcons"></a>
### Control_RemoveAllButtonSpawnIcons

```
void Control_RemoveAllButtonSpawnIcons(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_control_respawn_menu.nut`

<a id="Control_Respawn_SetKillerInfo"></a>
### Control_Respawn_SetKillerInfo

```
void Control_Respawn_SetKillerInfo( int attackerEHandle = -1, int victimEHandle = -1, int damageSourceID = -1, int damageType = -1, int totalDamage = -1, int hitCount = -1, int headShotBits = -1, float healthFrac = -1.0, float shieldFrac = -1.0, float blockTime = -1.0, string damageSourceName = "", string attackerNamer = "", string victimName = "", asset weaponIcon = $"", bool isMainWeapon = false )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_control_respawn_menu.nut`

<a id="Control_SetAllButtonsDisabled"></a>
### Control_SetAllButtonsDisabled

```
void Control_SetAllButtonsDisabled(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_control_respawn_menu.nut`

<a id="Control_SetAllButtonsEnabled"></a>
### Control_SetAllButtonsEnabled

```
void Control_SetAllButtonsEnabled(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_control_respawn_menu.nut`

<a id="CONTROL_SFX_SELECT_INVALID_SPAWN"></a>
### CONTROL_SFX_SELECT_INVALID_SPAWN

```
const string CONTROL_SFX_SELECT_INVALID_SPAWN = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/menu_control_respawn_menu.nut`

<a id="CONTROL_SFX_SELECT_VALID_SPAWN"></a>
### CONTROL_SFX_SELECT_VALID_SPAWN

```
const string CONTROL_SFX_SELECT_VALID_SPAWN = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/menu_control_respawn_menu.nut`

<a id="Control_UI_SpawnMenu_SetExpPercentAmountsForSpawns"></a>
### Control_UI_SpawnMenu_SetExpPercentAmountsForSpawns

```
void Control_UI_SpawnMenu_SetExpPercentAmountsForSpawns( int spawnOnObjectivePercent, int spawnOnBasePercent, bool isLateJoinPlayer )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_control_respawn_menu.nut`

<a id="ControlsGamepadPanel_GetConVarData"></a>
### ControlsGamepadPanel_GetConVarData

```
array<ConVarData> ControlsGamepadPanel_GetConVarData(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_controls_gamepad.nut`

<a id="ControlSpawnMenu_SetLoadoutAndLegendSelectMenuIsEnabled"></a>
### ControlSpawnMenu_SetLoadoutAndLegendSelectMenuIsEnabled

```
void ControlSpawnMenu_SetLoadoutAndLegendSelectMenuIsEnabled( bool isEnabled )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_control_respawn_menu.nut`

<a id="ControlSpawnMenu_UpdatePlayerLoadout"></a>
### ControlSpawnMenu_UpdatePlayerLoadout

```
void ControlSpawnMenu_UpdatePlayerLoadout(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_control_respawn_menu.nut`

<a id="ControlsPCPanel_GetConVarData"></a>
### ControlsPCPanel_GetConVarData

```
array<ConVarData> ControlsPCPanel_GetConVarData(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_controls_pc.nut`

<a id="ConVarData"></a>
### ConVarData

```
struct ConVarData
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/lobby_panel_settings.nut`

```
string conVar
int conVarType
string value
```

<a id="ConvertCursorToScreenPos"></a>
### ConvertCursorToScreenPos

```
vector ConvertCursorToScreenPos(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_survival_quick_inventory_v2.nut`

<a id="CreateBadgeToolTip"></a>
### CreateBadgeToolTip

```
ToolTipData CreateBadgeToolTip( ItemFlavor badge, ItemFlavor ornull character )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_banner_badges_v2.nut`

<a id="CreateFiringRangeOption"></a>
### CreateFiringRangeOption

```
FiringRangeOption CreateFiringRangeOption( string name, string description, void functionref( var button ) onChangeCallback )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_firing_range_settings.nut`

<a id="CreateSettingsConVarData"></a>
### CreateSettingsConVarData

```
ConVarData CreateSettingsConVarData( string conVar, int conVarType )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_settings.nut`

<a id="CreateTrainingModal"></a>
### CreateTrainingModal

```
var CreateTrainingModal( TutorialModalData data )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/training_modals_ui_manager.nut`

<a id="CTAData"></a>
### CTAData

```
struct CTAData
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/ui_vscript.gnut`

```
void functionref() showFunc
void functionref() visitFunc
```

<a id="CUSTOM_MATCH_CHAT_PERMISSION_ADMIN_ONLY"></a>
### CUSTOM_MATCH_CHAT_PERMISSION_ADMIN_ONLY

```
const string CUSTOM_MATCH_CHAT_PERMISSION_ADMIN_ONLY = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

<a id="CUSTOM_MATCH_CHAT_PERMISSION_ALL"></a>
### CUSTOM_MATCH_CHAT_PERMISSION_ALL

```
const string CUSTOM_MATCH_CHAT_PERMISSION_ALL = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

<a id="CUSTOM_MATCH_MODE_VARIANT_CUSTOM_ENDING"></a>
### CUSTOM_MATCH_MODE_VARIANT_CUSTOM_ENDING

```
const string CUSTOM_MATCH_MODE_VARIANT_CUSTOM_ENDING = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

<a id="CUSTOM_MATCH_MODE_VARIANT_DEFAULT"></a>
### CUSTOM_MATCH_MODE_VARIANT_DEFAULT

```
const string CUSTOM_MATCH_MODE_VARIANT_DEFAULT = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

<a id="CUSTOM_MATCH_MODE_VARIANT_NO_RING"></a>
### CUSTOM_MATCH_MODE_VARIANT_NO_RING

```
const string CUSTOM_MATCH_MODE_VARIANT_NO_RING = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

<a id="CUSTOM_MATCH_MODE_VARIANT_TOURNAMENT"></a>
### CUSTOM_MATCH_MODE_VARIANT_TOURNAMENT

```
const string CUSTOM_MATCH_MODE_VARIANT_TOURNAMENT = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

<a id="CUSTOM_MATCH_PLAYER_BIT_IS_MATCHMAKING"></a>
### CUSTOM_MATCH_PLAYER_BIT_IS_MATCHMAKING

```
const int CUSTOM_MATCH_PLAYER_BIT_IS_MATCHMAKING = ( 1 << 2 )
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

<a id="CUSTOM_MATCH_PLAYER_BIT_IS_PRELOADING"></a>
### CUSTOM_MATCH_PLAYER_BIT_IS_PRELOADING

```
const int CUSTOM_MATCH_PLAYER_BIT_IS_PRELOADING = ( 1 << 1 )
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

<a id="CUSTOM_MATCH_PLAYER_BIT_IS_READY"></a>
### CUSTOM_MATCH_PLAYER_BIT_IS_READY

```
const int CUSTOM_MATCH_PLAYER_BIT_IS_READY = ( 1 << 0 )
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

<a id="CUSTOM_MATCH_SETTING_AIM_ASSIST"></a>
### CUSTOM_MATCH_SETTING_AIM_ASSIST

```
const string CUSTOM_MATCH_SETTING_AIM_ASSIST = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

<a id="CUSTOM_MATCH_SETTING_ANONYMOUS_MODE"></a>
### CUSTOM_MATCH_SETTING_ANONYMOUS_MODE

```
const string CUSTOM_MATCH_SETTING_ANONYMOUS_MODE = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

<a id="CUSTOM_MATCH_SETTING_CHAT_PERMISSION"></a>
### CUSTOM_MATCH_SETTING_CHAT_PERMISSION

```
const string CUSTOM_MATCH_SETTING_CHAT_PERMISSION = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

<a id="CUSTOM_MATCH_SETTING_FILL_BOTS"></a>
### CUSTOM_MATCH_SETTING_FILL_BOTS

```
const string CUSTOM_MATCH_SETTING_FILL_BOTS = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

<a id="CUSTOM_MATCH_SETTING_LOBBY_NAME"></a>
### CUSTOM_MATCH_SETTING_LOBBY_NAME

```
const string CUSTOM_MATCH_SETTING_LOBBY_NAME = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

<a id="CUSTOM_MATCH_SETTING_MATCH_STATUS"></a>
### CUSTOM_MATCH_SETTING_MATCH_STATUS

```
const string CUSTOM_MATCH_SETTING_MATCH_STATUS = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

<a id="CUSTOM_MATCH_SETTING_PLAYLIST"></a>
### CUSTOM_MATCH_SETTING_PLAYLIST

```
const string CUSTOM_MATCH_SETTING_PLAYLIST = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

<a id="CUSTOM_MATCH_SETTING_RENAME_TEAM"></a>
### CUSTOM_MATCH_SETTING_RENAME_TEAM

```
const string CUSTOM_MATCH_SETTING_RENAME_TEAM = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

<a id="CUSTOM_MATCH_SETTING_SELF_ASSIGN"></a>
### CUSTOM_MATCH_SETTING_SELF_ASSIGN

```
const string CUSTOM_MATCH_SETTING_SELF_ASSIGN = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

<a id="CUSTOM_MATCH_STATUS_GAME_FOUND"></a>
### CUSTOM_MATCH_STATUS_GAME_FOUND

```
const string CUSTOM_MATCH_STATUS_GAME_FOUND = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

<a id="CUSTOM_MATCH_STATUS_MATCHMAKING"></a>
### CUSTOM_MATCH_STATUS_MATCHMAKING

```
const string CUSTOM_MATCH_STATUS_MATCHMAKING = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

<a id="CUSTOM_MATCH_STATUS_PREPARING"></a>
### CUSTOM_MATCH_STATUS_PREPARING

```
const string CUSTOM_MATCH_STATUS_PREPARING = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

<a id="CustomizeCharacterMenu_GetMenu"></a>
### CustomizeCharacterMenu_GetMenu

```
var CustomizeCharacterMenu_GetMenu(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_customize_character.nut`

<a id="CustomizeCharacterMenu_NextButton_OnActivate"></a>
### CustomizeCharacterMenu_NextButton_OnActivate

```
void CustomizeCharacterMenu_NextButton_OnActivate( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_customize_character.nut`

<a id="CustomizeCharacterMenu_PrevButton_OnActivate"></a>
### CustomizeCharacterMenu_PrevButton_OnActivate

```
void CustomizeCharacterMenu_PrevButton_OnActivate( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_customize_character.nut`

<a id="CustomizeCharacterMenu_SetCharacter"></a>
### CustomizeCharacterMenu_SetCharacter

```
void CustomizeCharacterMenu_SetCharacter( ItemFlavor character )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_customize_character.nut`

<a id="CustomizeWeaponMenu_SetCanNavigateBack"></a>
### CustomizeWeaponMenu_SetCanNavigateBack

```
void CustomizeWeaponMenu_SetCanNavigateBack( bool canNavigateBack )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_customize_weapon.nut`

<a id="CustomizeWeaponMenu_SetMasteryLevelVisible"></a>
### CustomizeWeaponMenu_SetMasteryLevelVisible

```
void CustomizeWeaponMenu_SetMasteryLevelVisible( bool visible )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_customize_weapon.nut`

<a id="CustomizeWeaponMenu_SetStartTab"></a>
### CustomizeWeaponMenu_SetStartTab

```
void CustomizeWeaponMenu_SetStartTab( int startTab )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_customize_weapon.nut`

<a id="CustomMatch_CloseLobbyMenu"></a>
### CustomMatch_CloseLobbyMenu

```
void CustomMatch_CloseLobbyMenu( string leaveHeader = "", string leaveDesc = "" )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_custom_match_dashboard.nut`

<a id="CustomMatch_DataChanged"></a>
### CustomMatch_DataChanged

```
void CustomMatch_DataChanged( CustomMatch_LobbyState data )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

<a id="CustomMatch_GetCategory"></a>
### CustomMatch_GetCategory

```
CustomMatchCategory ornull CustomMatch_GetCategory( int categoryIndex )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

<a id="CustomMatch_GetLocalPlayerData"></a>
### CustomMatch_GetLocalPlayerData

```
CustomMatch_LobbyPlayer CustomMatch_GetLocalPlayerData(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

<a id="CustomMatch_GetMap"></a>
### CustomMatch_GetMap

```
CustomMatchMap ornull CustomMatch_GetMap( int mapIndex )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

<a id="CustomMatch_GetPlaylist"></a>
### CustomMatch_GetPlaylist

```
CustomMatchPlaylist ornull CustomMatch_GetPlaylist( string playlistName )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

<a id="CustomMatch_GetSetting"></a>
### CustomMatch_GetSetting

```
string CustomMatch_GetSetting( string setting )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

<a id="CustomMatch_GetTeam"></a>
### CustomMatch_GetTeam

```
array<CustomMatch_LobbyPlayer> CustomMatch_GetTeam( int index )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

<a id="CustomMatch_HasPlaylistAccess"></a>
### CustomMatch_HasPlaylistAccess

```
bool CustomMatch_HasPlaylistAccess( string playlist )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_custom_match_options_select.nut`

<a id="CustomMatch_HasSetting"></a>
### CustomMatch_HasSetting

```
bool CustomMatch_HasSetting( string setting )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

<a id="CustomMatch_IsLocalAdmin"></a>
### CustomMatch_IsLocalAdmin

```
bool CustomMatch_IsLocalAdmin(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

<a id="CustomMatch_LockLocalSettings"></a>
### CustomMatch_LockLocalSettings

```
void CustomMatch_LockLocalSettings( bool lock )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

<a id="CustomMatch_MatchInProgress"></a>
### CustomMatch_MatchInProgress

```
bool CustomMatch_MatchInProgress(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_custom_match_dashboard.nut`

<a id="CustomMatch_PushMatchStats"></a>
### CustomMatch_PushMatchStats

```
void CustomMatch_PushMatchStats( int endTime, CustomMatch_MatchSummary summary )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

<a id="CustomMatch_RefreshPlaylists"></a>
### CustomMatch_RefreshPlaylists

```
void CustomMatch_RefreshPlaylists(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

<a id="CustomMatch_RestoreSettings"></a>
### CustomMatch_RestoreSettings

```
void CustomMatch_RestoreSettings(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

<a id="CustomMatch_ScoreboardUpdate"></a>
### CustomMatch_ScoreboardUpdate

```
void CustomMatch_ScoreboardUpdate( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_teams_scoreboard.nut`

<a id="CustomMatch_SetGameMode"></a>
### CustomMatch_SetGameMode

```
void CustomMatch_SetGameMode( CustomMatchCategory category )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

<a id="CustomMatch_SetSetting"></a>
### CustomMatch_SetSetting

```
void CustomMatch_SetSetting( string setting, string value, bool forceUpdate = false )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

<a id="CustomMatch_ShowKickDialog"></a>
### CustomMatch_ShowKickDialog

```
void CustomMatch_ShowKickDialog( array<CustomMatch_LobbyPlayer> players, bool autoCheck = false )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialog_custom_match_kick_players.nut`

<a id="CustomMatch_SubmitSettings"></a>
### CustomMatch_SubmitSettings

```
void CustomMatch_SubmitSettings(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

<a id="CustomMatchCategory"></a>
### CustomMatchCategory

```
struct CustomMatchCategory
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

```
string displayName
asset displayLogo
array<CustomMatchMap> maps
```

<a id="CustomMatchDashboard_UpdateAutoCloseTimer"></a>
### CustomMatchDashboard_UpdateAutoCloseTimer

```
void CustomMatchDashboard_UpdateAutoCloseTimer( bool showTimer, float currentTime )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_custom_match_dashboard.nut`

<a id="CustomMatchLobby_OnDragPlayer"></a>
### CustomMatchLobby_OnDragPlayer

```
void CustomMatchLobby_OnDragPlayer( CustomMatch_LobbyPlayer player )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_custom_match_lobby.nut`

<a id="CustomMatchLobby_OnSetTeamNameOpenOrClose"></a>
### CustomMatchLobby_OnSetTeamNameOpenOrClose

```
void CustomMatchLobby_OnSetTeamNameOpenOrClose( bool open )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_custom_match_lobby.nut`

<a id="CustomMatchMap"></a>
### CustomMatchMap

```
struct CustomMatchMap
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

```
string displayName
asset displayImage
int categoryIndex
table<string, CustomMatchPlaylist> playlists
```

<a id="CustomMatchPlaylist"></a>
### CustomMatchPlaylist

```
struct CustomMatchPlaylist
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

```
string playlistName
int playlistIndex
int mapIndex
int categoryIndex
```

<a id="CustomMatchSettings_OnOpen"></a>
### CustomMatchSettings_OnOpen

```
void CustomMatchSettings_OnOpen( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialog_custom_match_settings.nut`

<a id="CustomMatchTeamRoster_GetCorrectedTeamId"></a>
### CustomMatchTeamRoster_GetCorrectedTeamId

```
int CustomMatchTeamRoster_GetCorrectedTeamId( int teamIndex = 0, bool useIMCOffset = true )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_teams_scoreboard.nut`

<a id="DataDialog_AddCallback_OnClose"></a>
### DataDialog_AddCallback_OnClose

```
void DataDialog_AddCallback_OnClose( void functionref() callbackFunc = null )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_dialog.nut`

<a id="Date_Night_PopulateAboutText"></a>
### Date_Night_PopulateAboutText

```
array< featureTutorialTab > Date_Night_PopulateAboutText(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/date_night_about.nut`

<a id="DeactivateTab"></a>
### DeactivateTab

```
void DeactivateTab( TabData tabData )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="DeactivateTabIndex"></a>
### DeactivateTabIndex

```
void DeactivateTabIndex( TabData tabData, int tabIndex )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="DeathBoxListPanel_AddCategory"></a>
### DeathBoxListPanel_AddCategory

```
void DeathBoxListPanel_AddCategory( var panel, DeathBoxListPanelCategory category )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/_death_box_list_panel.gnut`

<a id="DeathBoxListPanel_AddItem"></a>
### DeathBoxListPanel_AddItem

```
void DeathBoxListPanel_AddItem( var panel, DeathBoxListPanelItem item )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/_death_box_list_panel.gnut`

<a id="DeathBoxListPanel_GetItemByKey"></a>
### DeathBoxListPanel_GetItemByKey

```
DeathBoxListPanelItem ornull DeathBoxListPanel_GetItemByKey( var panel, string itemKey )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/_death_box_list_panel.gnut`

<a id="DeathBoxListPanel_PerformLayout"></a>
### DeathBoxListPanel_PerformLayout

```
void DeathBoxListPanel_PerformLayout( DeathBoxListPanelData data, DeathBoxListPanelCategory ornull alteredCategory, int ornull alteredItemWithinCategoryIdx, bool wasSomethingAddedOrRemoved )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/_death_box_list_panel.gnut`

<a id="DeathBoxListPanel_RemoveItem"></a>
### DeathBoxListPanel_RemoveItem

```
void DeathBoxListPanel_RemoveItem( var panel, DeathBoxListPanelItem item )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/_death_box_list_panel.gnut`

<a id="DeathBoxListPanel_Reset"></a>
### DeathBoxListPanel_Reset

```
void DeathBoxListPanel_Reset( var panel )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/_death_box_list_panel.gnut`

<a id="DeathBoxListPanel_ScrollUpdateThread"></a>
### DeathBoxListPanel_ScrollUpdateThread

```
void DeathBoxListPanel_ScrollUpdateThread(  )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/_death_box_list_panel.gnut`

<a id="DeathBoxListPanel_SetActive"></a>
### DeathBoxListPanel_SetActive

```
void DeathBoxListPanel_SetActive( var panel, bool isActive )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/_death_box_list_panel.gnut`

<a id="DeathBoxListPanel_SetScrollBarColorAlpha"></a>
### DeathBoxListPanel_SetScrollBarColorAlpha

```
void DeathBoxListPanel_SetScrollBarColorAlpha( var panel, vector col, float alpha )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/_death_box_list_panel.gnut`

<a id="DeathBoxListPanel_VMInit"></a>
### DeathBoxListPanel_VMInit

```
void DeathBoxListPanel_VMInit(  )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/_death_box_list_panel.gnut`

<a id="DeathBoxListPanelCategory"></a>
### DeathBoxListPanelCategory

```
struct DeathBoxListPanelCategory
```
- kind script; VM CLIENT; family ui; struct; source `scripts/vscripts/ui/_death_box_list_panel.gnut`

```
string key
string sortOrdinal
string headerLabel
int headerHeight
int itemWidth
int itemHeight
int itemPadding
int bottomPadding
int index = -1
array<DeathBoxListPanelItem> itemList
bool everHadItems = false
int rowCount
int posY
int totalHeight
var allocatedHeaderPanel
```

<a id="DeathBoxListPanelData"></a>
### DeathBoxListPanelData

```
struct DeathBoxListPanelData
```
- kind script; VM CLIENT; family ui; struct; source `scripts/vscripts/ui/_death_box_list_panel.gnut`

```
int edgePadding
int maxRowWidth
bool anchorCategoryHeadersToTop
bool sortAscending = true
RGBA ornull scrollBarColor
void functionref( DeathBoxListPanelData, DeathBoxListPanelItem ) itemBindCallback
void functionref( DeathBoxListPanelData, DeathBoxListPanelItem ) itemUnbindCallback
void functionref( DeathBoxListPanelData, DeathBoxListPanelItem ) itemClickCallback
void functionref( DeathBoxListPanelData, DeathBoxListPanelItem ) itemClickRightCallback
void functionref( DeathBoxListPanelData, DeathBoxListPanelItem ) itemFocusGetCallback
void functionref( DeathBoxListPanelData, DeathBoxListPanelItem ) itemFocusLoseCallback
bool functionref( DeathBoxListPanelData, DeathBoxListPanelItem, int keyId, bool isDown ) itemKeyEventHandler
void functionref( DeathBoxListPanelData, DeathBoxListPanelItem, string command ) itemCommandEventHandler
void functionref( DeathBoxListPanelData, DeathBoxListPanelCategory ) categoryHeaderBindCallback
void functionref( DeathBoxListPanelData, DeathBoxListPanelCategory ) categoryHeaderUnbindCallback
var panel
var scrollbar
array<var> categoryHeaders
array<var> itemButtons
array<var> availableCategoryHeaders
array<var> availableItemButtons
array<DeathBoxListPanelCategory> categoryList
table<string, DeathBoxListPanelCategory> categoriesByKey
table<string, DeathBoxListPanelItem> itemsByKey
table<DeathBoxListPanelCategory, void> visibleCategoriesSet
table<DeathBoxListPanelItem, void> visibleItemsSet
int totalContentsHeight
bool isActive
bool isScrollBarHeld
float scrollOffsetCurr
var lastFocusedElem
bool haveDoneFirstFocus
```

<a id="DeathBoxListPanelItem"></a>
### DeathBoxListPanelItem

```
struct DeathBoxListPanelItem
```
- kind script; VM CLIENT; family ui; struct; source `scripts/vscripts/ui/_death_box_list_panel.gnut`

```
string categoryKey
string key
string sortOrdinal
int index = -1
int posXInCategorySpace
int posYInCategorySpace
var allocatedButton
```

<a id="DeathBoxListPanelRow"></a>
### DeathBoxListPanelRow

```
struct DeathBoxListPanelRow
```
- kind script; VM CLIENT; family ui; struct; source `scripts/vscripts/ui/_death_box_list_panel.gnut`

```
array<DeathBoxListPanelItem> items
```

<a id="DeathScreen_UpdateConnectingUI"></a>
### DeathScreen_UpdateConnectingUI

```
bool DeathScreen_UpdateConnectingUI( string statusText )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_death_screen.nut`

<a id="DeathScreenClearOnNavForwardCallback"></a>
### DeathScreenClearOnNavForwardCallback

```
void DeathScreenClearOnNavForwardCallback( int tabIndex )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_death_screen.nut`

<a id="DeathScreenGetChild"></a>
### DeathScreenGetChild

```
var DeathScreenGetChild( string childName )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_death_screen.nut`

<a id="DeathScreenGetHeader"></a>
### DeathScreenGetHeader

```
var DeathScreenGetHeader(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_death_screen.nut`

<a id="DeathScreenIsOpen"></a>
### DeathScreenIsOpen

```
bool DeathScreenIsOpen(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_death_screen.nut`

<a id="DeathScreenOnBlockButtonClick"></a>
### DeathScreenOnBlockButtonClick

```
void DeathScreenOnBlockButtonClick( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_death_screen.nut`

<a id="DeathScreenOnReportButtonClick"></a>
### DeathScreenOnReportButtonClick

```
void DeathScreenOnReportButtonClick( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_death_screen.nut`

<a id="DeathScreenPingRespawn"></a>
### DeathScreenPingRespawn

```
void DeathScreenPingRespawn( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_death_screen.nut`

<a id="DeathScreenSetOnNavForwardCallback"></a>
### DeathScreenSetOnNavForwardCallback

```
void DeathScreenSetOnNavForwardCallback( int tabIndex, bool functionref() cb )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_death_screen.nut`

<a id="DeathScreenSetPassesProgressAsSeen"></a>
### DeathScreenSetPassesProgressAsSeen

```
void DeathScreenSetPassesProgressAsSeen(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_death_screen.nut`

<a id="DeathScreenSkipDeathCam"></a>
### DeathScreenSkipDeathCam

```
void DeathScreenSkipDeathCam( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_death_screen.nut`

<a id="DeathScreenSkipRecap"></a>
### DeathScreenSkipRecap

```
void DeathScreenSkipRecap( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_death_screen.nut`

<a id="DeathScreenSpectateNext"></a>
### DeathScreenSpectateNext

```
void DeathScreenSpectateNext( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_death_screen.nut`

<a id="DeathScreenTryToggleGladCard"></a>
### DeathScreenTryToggleGladCard

```
void DeathScreenTryToggleGladCard( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_death_screen.nut`

<a id="DeathScreenTryToggleUpgradesOnGladCard"></a>
### DeathScreenTryToggleUpgradesOnGladCard

```
void DeathScreenTryToggleUpgradesOnGladCard( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_death_screen.nut`

<a id="DeathScreenUpdateCursor"></a>
### DeathScreenUpdateCursor

```
void DeathScreenUpdateCursor(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_death_screen.nut`

<a id="DEFAULT_INVENTORY_COLS"></a>
### DEFAULT_INVENTORY_COLS

```
const int DEFAULT_INVENTORY_COLS = 8
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/panel_survival_quick_inventory_v2.nut`

<a id="DEFAULT_INVENTORY_ROWS"></a>
### DEFAULT_INVENTORY_ROWS

```
const int DEFAULT_INVENTORY_ROWS = 2
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/panel_survival_quick_inventory_v2.nut`

<a id="DemoControls_Close"></a>
### DemoControls_Close

```
void DemoControls_Close(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_demo_controls.nut`

<a id="DemoControls_Open"></a>
### DemoControls_Open

```
void DemoControls_Open(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_demo_controls.nut`

<a id="DeregisterTabNavigationInput"></a>
### DeregisterTabNavigationInput

```
void DeregisterTabNavigationInput(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="DeregisterWalletButtonPressCallbacks"></a>
### DeregisterWalletButtonPressCallbacks

```
void DeregisterWalletButtonPressCallbacks(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_store.nut`

<a id="DEV_ExecBoundDevMenuCommand"></a>
### DEV_ExecBoundDevMenuCommand

```
void DEV_ExecBoundDevMenuCommand(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_dev.nut`

<a id="DEV_InitCodeDevMenu"></a>
### DEV_InitCodeDevMenu

```
void DEV_InitCodeDevMenu(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_dev.nut`

<a id="DEV_InitLoadoutDevSubMenu"></a>
### DEV_InitLoadoutDevSubMenu

```
void DEV_InitLoadoutDevSubMenu(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_dev.nut`

<a id="DevHud_Apply"></a>
### DevHud_Apply

```
void DevHud_Apply(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_dev.nut`

<a id="DevHud_IsHidden"></a>
### DevHud_IsHidden

```
bool DevHud_IsHidden(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_dev.nut`

<a id="DevHud_SetHidden"></a>
### DevHud_SetHidden

```
void DevHud_SetHidden( bool hidden )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_dev.nut`

<a id="DevHud_Toggle"></a>
### DevHud_Toggle

```
void DevHud_Toggle(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_dev.nut`

<a id="DevMenu_SetInfiniteAbilities"></a>
### DevMenu_SetInfiniteAbilities

```
void DevMenu_SetInfiniteAbilities( bool enable )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_dev.nut`

<a id="DevMenu_ToggleBG"></a>
### DevMenu_ToggleBG

```
void DevMenu_ToggleBG(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_dev.nut`

<a id="DialogButtonData"></a>
### DialogButtonData

```
struct DialogButtonData
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/ui_vscript.gnut`

```
string label
void functionref() activateFunc
string focusMessage
bool startFocused
void functionref( table payload ) activateFuncEx
table payload
bool isDisabled = false
vector customColor = <1, 1, 1>
```

<a id="DialogData"></a>
### DialogData

```
struct DialogData
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/ui_vscript.gnut`

```
var menu
string header
string message
DialogMessageRuiData & ruiMessage
array messageColor = [161, 161, 161, 255]
asset image
asset rightImage = $""
bool forceChoice = false
bool noChoice = false
bool noChoiceWithNavigateBack = false
bool showPCBackButton = false
float inputDisableTime = 0
table<int, bool> coloredButton
bool darkenBackground = false
bool useFullMessageHeight = false
float timeoutDuration = -1
int magicNumber = 0
bool showSpinner = false
array<DialogButtonData> buttonData
array<DialogFooterData> footerData
```

<a id="DialogFlow"></a>
### DialogFlow

```
void DialogFlow(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="DialogFlow_DidCausePotentiallyInterruptingPopup"></a>
### DialogFlow_DidCausePotentiallyInterruptingPopup

```
void DialogFlow_DidCausePotentiallyInterruptingPopup(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="DialogFlow_ShouldOpenPromoDialog"></a>
### DialogFlow_ShouldOpenPromoDialog

```
bool DialogFlow_ShouldOpenPromoDialog(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/promoUM.nut`

<a id="DialogFooterData"></a>
### DialogFooterData

```
struct DialogFooterData
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/ui_vscript.gnut`

```
string label
void functionref() activateFunc
```

<a id="dialogFooterData"></a>
### dialogFooterData

```
struct dialogFooterData
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/dialogs/feature_tutorial.nut`

```
string label
```

<a id="DialogMessageRuiData"></a>
### DialogMessageRuiData

```
struct DialogMessageRuiData
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/ui_vscript.gnut`

```
string message = ""
vector style1Color = <1, 1, 1>
vector style2Color = <0.5, 0.5, 0.5>
vector style3Color = <0.5, 0.5, 0.5>
float style1FontScale = 1.0
float style2FontScale = 1.0
float style3FontScale = 1.0
```

<a id="DidImagePakLoadFail"></a>
### DidImagePakLoadFail

```
bool DidImagePakLoadFail( string rpakName )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/image_pak_load.nut`

<a id="DisablePrivateMatchSpectCharSelectMenu"></a>
### DisablePrivateMatchSpectCharSelectMenu

```
void DisablePrivateMatchSpectCharSelectMenu(  )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/menu_private_match_spec_char_select.nut`

<a id="DiscardVideoSettingsDialog"></a>
### DiscardVideoSettingsDialog

```
void DiscardVideoSettingsDialog( var panel, int desiredTabIndex = -1 )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_video.nut`

<a id="DismissGamemodeSelector"></a>
### DismissGamemodeSelector

```
void DismissGamemodeSelector(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="DismissGamemodeSelectorAndRefresh"></a>
### DismissGamemodeSelectorAndRefresh

```
void DismissGamemodeSelectorAndRefresh(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/panel_gamemode_select_public.nut`

<a id="DismissGamemodeSelectorModal"></a>
### DismissGamemodeSelectorModal

```
void DismissGamemodeSelectorModal( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="DisplaySetTeamNameDialog"></a>
### DisplaySetTeamNameDialog

```
void DisplaySetTeamNameDialog( int teamIndex, string teamName )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_postgame_private_match.nut`

<a id="DoesPlaylistRequireNewPlayerOrientation"></a>
### DoesPlaylistRequireNewPlayerOrientation

```
bool DoesPlaylistRequireNewPlayerOrientation( string playlist )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_lobby_playlist_utility.nut`

<a id="DoesPlaylistRequireTraining"></a>
### DoesPlaylistRequireTraining

```
bool DoesPlaylistRequireTraining( string playlist )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_lobby_playlist_utility.nut`

<a id="DoNonlocalPlayerPartyMembersNeedToCompleteNewPlayerOrientation"></a>
### DoNonlocalPlayerPartyMembersNeedToCompleteNewPlayerOrientation

```
bool DoNonlocalPlayerPartyMembersNeedToCompleteNewPlayerOrientation(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_lobby_playlist_utility.nut`

<a id="eAccessibilityHint"></a>
### eAccessibilityHint

```
enum eAccessibilityHint
```
- kind script; VM UI; family ui; enum; source `scripts/vscripts/ui/menu_accessibility_dialog.nut`

```
LAUNCH_TO_LOBBY
LOBBY_CHAT
_COUNT
```

<a id="eBattlepassUMType"></a>
### eBattlepassUMType

```
enum eBattlepassUMType
```
- kind script; VM UI; family ui; enum; source `scripts/vscripts/ui/_promo_data.nut`

```
NONE = 0
MESSAGE = 1
DEEPLINK = 2
```

<a id="eBotRoyaleSettings"></a>
### eBotRoyaleSettings

```
enum eBotRoyaleSettings
```
- kind script; VM UI; family ui; enum; source `scripts/vscripts/ui/panel_bot_royale_settings_general.nut`

```
BOT_DIFFCULTY
COUNT_
```

<a id="eConVarType"></a>
### eConVarType

```
enum eConVarType
```
- kind script; VM UI; family ui; enum; source `scripts/vscripts/ui/lobby_panel_settings.nut`

```
INT
STRING
FLOAT
BOOL
```

<a id="eDialogResult"></a>
### eDialogResult

```
enum eDialogResult
```
- kind script; VM UI; family ui; enum; source `scripts/vscripts/ui/dialogs/confirm_dialog.nut`

```
CANCEL
YES
NO
```

<a id="eDirection"></a>
### eDirection

```
enum eDirection
```
- kind script; VM UI; family ui; enum; source `scripts/vscripts/ui/ui_utility.gnut`

```
NONE = -1
LEFT = 0
RIGHT = 1
UP = 2
DOWN = 3
_count
```

<a id="EDIT_LOADOUT_SELECTS"></a>
### EDIT_LOADOUT_SELECTS

```
const bool EDIT_LOADOUT_SELECTS = true
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/_menus.nut`

<a id="eGamemodeCategory"></a>
### eGamemodeCategory

```
enum eGamemodeCategory
```
- kind script; VM UI; family ui; enum; source `scripts/vscripts/ui/lobby_panel_gamemodes.nut`
- 0..2 are both a classification and a view; ALL is a view only; OTHER is a classification only and surfaces under the ALL view.

```
BATTLE_ROYALE
MIXTAPE
SANDBOX
ALL
OTHER
```

<a id="eGridBackgroundScaleMode"></a>
### eGridBackgroundScaleMode

```
enum eGridBackgroundScaleMode
```
- kind script; VM UI; family ui; enum; source `scripts/vscripts/ui/_grid_panel.gnut`

```
NONE
STRETCH
ASPECT_FIT
ASPECT_X
ASPECT_Y
```

<a id="eGridPanelFillDirection"></a>
### eGridPanelFillDirection

```
enum eGridPanelFillDirection
```
- kind script; VM UI; family ui; enum; source `scripts/vscripts/ui/_grid_panel.gnut`

```
DOWN
RIGHT
LEFT
```

<a id="eGridPanelUpdateFlags"></a>
### eGridPanelUpdateFlags

```
enum eGridPanelUpdateFlags
```
- kind script; VM UI; family ui; enum; source `scripts/vscripts/ui/_grid_panel.gnut`

```
NONE = 0
UPDATE_ALL = ( 1 << 0 )
RETURN_TO_BASE = ( 1 << 1 )
ASSIGN_TILE_INDEXES = ( 1 << 2 )
UPDATE_TILE_VISIBILITY = ( 1 << 3 )
UPDATE_TILE_BINDS = ( 1 << 4 )
UPDATE_DIVIDERS = ( 1 << 5 )
UPDATE_HIDDEN_ELEMENTS = ( 1 << 6 )
UPDATE_TILE_SIZES = ( 1 << 7 )
UPDATE_LAYOUT = ( 1 << 8 )
UPDATE_BACKGROUND = ( 1 << 9 )
```

<a id="eHighlight"></a>
### eHighlight

```
enum eHighlight
```
- kind script; VM CLIENT; family ui; enum; source `scripts/vscripts/ui/training_modals_ui_manager.nut`

```
HEALTH_KIT
TACTICAL
ABILITY
```

<a id="eInviteReason"></a>
### eInviteReason

```
enum eInviteReason
```
- kind script; VM UI; family ui; enum; source `scripts/vscripts/ui/social_event_popup.nut`

```
REASON_00_NONE
REASON_01_TRIOS
REASON_02_DUOS
REASON_03_ARENAS
REASON_04_RANKED
REASON_06_ANYMODE
REASON_07_GRINDING
_count
```

<a id="EmbeddedText_Init"></a>
### EmbeddedText_Init

```
void EmbeddedText_Init(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_embedded_text.nut`

<a id="EmitUISoundsInSequence"></a>
### EmitUISoundsInSequence

```
void EmitUISoundsInSequence( var handle, array<string> events )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_utility.gnut`

<a id="EmotesPanel_CreateTabs"></a>
### EmotesPanel_CreateTabs

```
void EmotesPanel_CreateTabs(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_character_emotes.nut`

<a id="EmotesPanel_DestroyTabs"></a>
### EmotesPanel_DestroyTabs

```
void EmotesPanel_DestroyTabs(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_character_emotes.nut`

<a id="EnableAutoRetryConnect"></a>
### EnableAutoRetryConnect

```
void EnableAutoRetryConnect(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_main.nut`

<a id="EnableCharacterChangeInFiringRange"></a>
### EnableCharacterChangeInFiringRange

```
void EnableCharacterChangeInFiringRange( bool enable )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_system.nut`

<a id="EnablePrivateMatchGameStatusMenu"></a>
### EnablePrivateMatchGameStatusMenu

```
void EnablePrivateMatchGameStatusMenu( bool doEnable )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_gamestatus_private_match.nut`

<a id="EnablePrivateMatchSpectCharSelectMenu"></a>
### EnablePrivateMatchSpectCharSelectMenu

```
void EnablePrivateMatchSpectCharSelectMenu( bool doEnable )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_private_match_spec_char_select.nut`

<a id="EndMatchDialog"></a>
### EndMatchDialog

```
void EndMatchDialog(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_dialog.nut`

<a id="EnterLobbySurveyReset"></a>
### EnterLobbySurveyReset

```
void EnterLobbySurveyReset(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="ePakType"></a>
### ePakType

```
enum ePakType
```
- kind script; VM CLIENT, UI; family ui; enum; source `scripts/vscripts/ui/image_pak_load.nut`

```
DEFAULT
DL_PROMO
DL_MINI_PROMO
DL_STORE_TALL
DL_STORE_SHORT
DL_STORE_SALE
DL_STORE_EVENT_WIDE_SHORT
DL_STORE_EVENT_WIDE_MEDIUM
DL_STORE_EVENT_TALL
DL_STORE_EVENT_SHORT
DL_BATTLEPASS_UM
```

<a id="ePlatformIdentity"></a>
### ePlatformIdentity

```
enum ePlatformIdentity
```
- kind script; VM UI; family ui; enum; source `scripts/vscripts/ui/bridge_lobby.nut`
- Mirrors PlatformIdentityState_t in the SDK. Keep in step.

```
NOT_REQUIRED = 0
PENDING = 1
READY = 2
SLOW = 3
```

<a id="ePlaylistState"></a>
### ePlaylistState

```
enum ePlaylistState
```
- kind script; VM UI; family ui; enum; source `scripts/vscripts/ui/ui_lobby_playlist_utility.nut`

```
AVAILABLE
NO_PLAYLIST
TRAINING_REQUIRED
COMPLETED_TRAINING_REQUIRED
COMPLETED_ORIENTATION_REQUIRED
PARTY_SIZE_OVER
LOCKED
RANKED_ACCESS_REQUIRED
RANKED_LEVEL_REQUIRED
RANKED_LARGE_RANK_DIFFERENCE
RANKED_NOT_INITIALIZED
RANKED_MATCH_ABANDON_DELAY
RANKED_WAIT_FOR_NEW_SPLIT
RANKED_MATCH_PATCH_REQUIRED
RANKED_MATCH_SEASON_ENDING
RANKED_SOLO_QUEUE_ONLY
ACCOUNT_LEVEL_REQUIRED
ROTATION_GROUP_MISMATCH
DEV_PLAYTEST
LOCKED_FOR_EVENT
_COUNT
```

<a id="eProgressionTrayPage"></a>
### eProgressionTrayPage

```
enum eProgressionTrayPage
```
- kind script; VM UI; family ui; enum; source `scripts/vscripts/ui/progression_tray.nut`

```
TRACKED
DAILY
NEWPLAYER
RETURNING_PLAYER
ROAD_TO_RANKED
RANKED
EVENT_SHOP
EVENT_BUFFET
EVENT_CUSTOM
CHALLENGE_TRIAL
LEGEND_PASS
BATTLEPASS_WEEKLY
REPUTATION
```

<a id="ePurchaseDialogStatus"></a>
### ePurchaseDialogStatus

```
enum ePurchaseDialogStatus
```
- kind script; VM UI; family ui; enum; source `scripts/vscripts/ui/dialogs/confirm_purchase.nut`

```
INACTIVE = 0
AWAITING_USER_CONFIRMATION = 1
WORKING = 2
FINISHED_SUCCESS = 3
FINISHED_FAILURE = 4
```

<a id="eSurveyType"></a>
### eSurveyType

```
enum eSurveyType
```
- kind script; VM UI; family ui; enum; source `scripts/vscripts/ui/_surveys.nut`

```
POSTGAME
ENTER_LOBBY
_COUNT
```

<a id="eTabBackground"></a>
### eTabBackground

```
enum eTabBackground
```
- kind script; VM UI; family ui; enum; source `scripts/vscripts/ui/_tabs.nut`

```
NONE
DEATH
STANDARD
CAPSTONE
HUB
```

<a id="eTabDirection"></a>
### eTabDirection

```
enum eTabDirection
```
- kind script; VM UI; family ui; enum; source `scripts/vscripts/ui/_tabs.nut`

```
PREV
NEXT
```

<a id="eTrainingExemptionState"></a>
### eTrainingExemptionState

```
enum eTrainingExemptionState
```
- kind script; VM UI; family ui; enum; source `scripts/vscripts/ui/ui_lobby_playlist_utility.nut`

```
UNINITIALIZED
FALSE
TRUE
```

<a id="eVideoPanelContext"></a>
### eVideoPanelContext

```
enum eVideoPanelContext
```
- kind script; VM UI; family ui; enum; source `scripts/vscripts/ui/ui_utility.gnut`

```
ALL
CLIENT
UI
```

<a id="eVideoPanelPinPositions"></a>
### eVideoPanelPinPositions

```
enum eVideoPanelPinPositions
```
- kind script; VM UI; family ui; enum; source `scripts/vscripts/ui/ui_utility.gnut`

```
TOP_LEFT
TOP_RIGHT
BOTTOM_LEFT
BOTTOM_RIGHT
TOP
RIGHT
BOTTOM
LEFT
CENTER
```

<a id="eVideoSkipRule"></a>
### eVideoSkipRule

```
enum eVideoSkipRule
```
- kind script; VM UI; family ui; enum; source `scripts/vscripts/ui/menu_play_video.nut`

```
INSTANT
HOLD
NO_SKIP
```

<a id="ExecCurrentGamepadButtonConfig"></a>
### ExecCurrentGamepadButtonConfig

```
void ExecCurrentGamepadButtonConfig(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_gamepad_layout.nut`

<a id="ExecCurrentGamepadStickConfig"></a>
### ExecCurrentGamepadStickConfig

```
void ExecCurrentGamepadStickConfig(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_gamepad_layout.nut`

<a id="FancyLabelFadeIn"></a>
### FancyLabelFadeIn

```
void FancyLabelFadeIn( var menu, var label, int xOffset = 0, int yOffset = 300, bool flicker = true, float duration = 0.15, bool isPanel = false, float delay = 0.0, string soundAlias = "" )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menu_utility.nut`

<a id="FancyLabelFadeOut"></a>
### FancyLabelFadeOut

```
void FancyLabelFadeOut( var menu, var label, int xOffset = 0, int yOffset = -300, float duration = 0.15, bool isPanel = false )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menu_utility.nut`

<a id="FEATURE_EVENT_BOOSTED_TUTORIAL"></a>
### FEATURE_EVENT_BOOSTED_TUTORIAL

```
const string FEATURE_EVENT_BOOSTED_TUTORIAL = " "
```
- kind script; VM CLIENT, UI; family ui; const; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="FeatureHasTutorialTabs"></a>
### FeatureHasTutorialTabs

```
bool FeatureHasTutorialTabs( string feature )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/feature_tutorial.nut`

<a id="FeatureTutorial_GetFeatureTabs"></a>
### FeatureTutorial_GetFeatureTabs

```
array< featureTutorialTab > FeatureTutorial_GetFeatureTabs( string feature )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/feature_tutorial.nut`

<a id="FeatureTutorial_GetGameModeName"></a>
### FeatureTutorial_GetGameModeName

```
string FeatureTutorial_GetGameModeName(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/feature_tutorial.nut`

<a id="FeatureTutorial_GetLocalizedDescription"></a>
### FeatureTutorial_GetLocalizedDescription

```
string FeatureTutorial_GetLocalizedDescription( featureTutorialData data )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/feature_tutorial.nut`

<a id="featureTutorialData"></a>
### featureTutorialData

```
struct featureTutorialData
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/dialogs/feature_tutorial.nut`

```
string title
string description
asset image
array< string > descArgs
array< featureTutorialTableData > tableData
bool hasImage
float columnWidth
```

<a id="FeatureTutorialDialog_GetPlaylistName"></a>
### FeatureTutorialDialog_GetPlaylistName

```
string FeatureTutorialDialog_GetPlaylistName(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/feature_tutorial.nut`

<a id="featureTutorialFooterData"></a>
### featureTutorialFooterData

```
struct featureTutorialFooterData
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/dialogs/feature_tutorial.nut`

```
string title
string titleGamepad
void functionref( var ) callbackFunc
```

<a id="featureTutorialTab"></a>
### featureTutorialTab

```
struct featureTutorialTab
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/dialogs/feature_tutorial.nut`

```
string tabName
string footerNote
array< featureTutorialData > rules
array< featureTutorialFooterData > footerData
```

<a id="featureTutorialTabDataModel"></a>
### featureTutorialTabDataModel

```
struct featureTutorialTabDataModel
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/dialogs/feature_tutorial.nut`

```
string tabName
string footerNote
array< featureTutorialData > rules
array< dialogFooterData > dialogFooterData
```

<a id="featureTutorialTableData"></a>
### featureTutorialTableData

```
struct featureTutorialTableData
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/dialogs/feature_tutorial.nut`

```
string leftString
string rightString
```

<a id="FillButton_OnActivate"></a>
### FillButton_OnActivate

```
void FillButton_OnActivate( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="FindFriendDialog_OnSearchResult"></a>
### FindFriendDialog_OnSearchResult

```
void FindFriendDialog_OnSearchResult( int error, string errorReason, array<EadpQuerryPlayerData> results )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/find_friend.nut`

<a id="Firing_Range_SetCombatRangeSetting"></a>
### Firing_Range_SetCombatRangeSetting

```
void Firing_Range_SetCombatRangeSetting( int setting, float value )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_firing_range_settings_general.nut`

<a id="Firing_Range_SetDummieSetting"></a>
### Firing_Range_SetDummieSetting

```
void Firing_Range_SetDummieSetting( int setting, float value )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_firing_range_settings_general.nut`

<a id="Firing_Range_SetDynStatsState"></a>
### Firing_Range_SetDynStatsState

```
void Firing_Range_SetDynStatsState( bool value )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_firing_range_settings_general.nut`

<a id="Firing_Range_SetDynTimerState"></a>
### Firing_Range_SetDynTimerState

```
void Firing_Range_SetDynTimerState( bool value )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_firing_range_settings_general.nut`

<a id="Firing_Range_SetFriendlyFire"></a>
### Firing_Range_SetFriendlyFire

```
void Firing_Range_SetFriendlyFire( bool value )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_firing_range_settings_general.nut`

<a id="Firing_Range_SetFullCombatDummies"></a>
### Firing_Range_SetFullCombatDummies

```
void Firing_Range_SetFullCombatDummies( bool value )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_firing_range_settings_general.nut`

<a id="Firing_Range_SetGeneralSetting"></a>
### Firing_Range_SetGeneralSetting

```
void Firing_Range_SetGeneralSetting( int setting, float value )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_firing_range_settings_general.nut`

<a id="Firing_Range_SetInfiniteHealing"></a>
### Firing_Range_SetInfiniteHealing

```
void Firing_Range_SetInfiniteHealing( bool value )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_firing_range_settings_general.nut`

<a id="Firing_Range_SetIsRangeMaster"></a>
### Firing_Range_SetIsRangeMaster

```
void Firing_Range_SetIsRangeMaster( bool value )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_firing_range_settings_general.nut`

<a id="FiringRangeOption"></a>
### FiringRangeOption

```
struct FiringRangeOption
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/panel_firing_range_settings.nut`

```
string setting
string name
string description
void functionref( var button ) onChangeCallback = null
```

<a id="FlashElement"></a>
### FlashElement

```
void FlashElement( var menu, var element, int numberFlashes = 4, float speedScale = 1.0, int maxAlpha = 255, float delay = 0.0 )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menu_utility.nut`

<a id="ForceSocialMenuUpdate"></a>
### ForceSocialMenuUpdate

```
void ForceSocialMenuUpdate(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_social.nut`

<a id="FreeDM_PopulateAboutText"></a>
### FreeDM_PopulateAboutText

```
array< featureTutorialTab > FreeDM_PopulateAboutText(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/freedm_about.nut`

<a id="FreeroamWeaponsMenu_IsOpenReady"></a>
### FreeroamWeaponsMenu_IsOpenReady

```
bool FreeroamWeaponsMenu_IsOpenReady(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_freeroam_weapons.nut`

<a id="FreeroamWeaponsMenu_Open"></a>
### FreeroamWeaponsMenu_Open

```
void FreeroamWeaponsMenu_Open(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_freeroam_weapons.nut`

<a id="FreeroamWeaponsMenu_SetupCategory"></a>
### FreeroamWeaponsMenu_SetupCategory

```
void FreeroamWeaponsMenu_SetupCategory( var catIdVar )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_freeroam_weapons.nut`

<a id="FreeroamWeaponsMenu_SetupRoot"></a>
### FreeroamWeaponsMenu_SetupRoot

```
void FreeroamWeaponsMenu_SetupRoot(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_freeroam_weapons.nut`

<a id="FreeroamWeaponsMenu_SetupWeapon"></a>
### FreeroamWeaponsMenu_SetupWeapon

```
void FreeroamWeaponsMenu_SetupWeapon( var payloadVar )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_freeroam_weapons.nut`

<a id="FS_1v1_SettingsMenu_Close"></a>
### FS_1v1_SettingsMenu_Close

```
void FS_1v1_SettingsMenu_Close(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/fs_1v1/settingsmenu.nut`

<a id="FS_1v1_SettingsMenu_Open"></a>
### FS_1v1_SettingsMenu_Open

```
void FS_1v1_SettingsMenu_Open(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/fs_1v1/settingsmenu.nut`

<a id="FsCreate_RefreshMode"></a>
### FsCreate_RefreshMode

```
void FsCreate_RefreshMode(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_create.nut`

<a id="FsLocalMatch_SetContext"></a>
### FsLocalMatch_SetContext

```
void FsLocalMatch_SetContext( string label, string refusal, bool canRetry )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_fs_localmatch.nut`

<a id="FsPlay_CanPlay"></a>
### FsPlay_CanPlay

```
bool FsPlay_CanPlay(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_play.nut`

<a id="FsPlay_Init"></a>
### FsPlay_Init

```
void FsPlay_Init( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_play.nut`

<a id="FsPlay_IsActive"></a>
### FsPlay_IsActive

```
bool FsPlay_IsActive(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_play.nut`

<a id="FsPlay_MapCount"></a>
### FsPlay_MapCount

```
int FsPlay_MapCount(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_play.nut`

<a id="FsPlay_NoteTag"></a>
### FsPlay_NoteTag

```
string FsPlay_NoteTag( string text )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_play.nut`

<a id="FsPlay_Play"></a>
### FsPlay_Play

```
void FsPlay_Play(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_play.nut`

<a id="FsPlay_ReadyText"></a>
### FsPlay_ReadyText

```
string FsPlay_ReadyText(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_play.nut`

<a id="FsPlay_RefreshMode"></a>
### FsPlay_RefreshMode

```
void FsPlay_RefreshMode(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_play.nut`

<a id="FsPlay_SelectFamily"></a>
### FsPlay_SelectFamily

```
void FsPlay_SelectFamily( string id )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_play.nut`

<a id="FsPlay_SetMembers"></a>
### FsPlay_SetMembers

```
void FsPlay_SetMembers( string blob )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_play.nut`

<a id="FsPlay_SyncSelectedPlaylist"></a>
### FsPlay_SyncSelectedPlaylist

```
void FsPlay_SyncSelectedPlaylist(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_play.nut`
- The retail button, ready state and lobby stage all read the selected playlist.

<a id="FsPlay_TileImageKey"></a>
### FsPlay_TileImageKey

```
string FsPlay_TileImageKey( string group )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_play.nut`
- Art for a mode whose playlist names none.

<a id="FsPlay_TrayActive"></a>
### FsPlay_TrayActive

```
bool FsPlay_TrayActive(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_play.nut`
- Patch notes in the progression tray: one release per page, five changes per page as challenge rows

<a id="FsPlay_UpdateSelectButton"></a>
### FsPlay_UpdateSelectButton

```
void FsPlay_UpdateSelectButton( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_play.nut`

<a id="GameMenuButton_OnActivate"></a>
### GameMenuButton_OnActivate

```
void GameMenuButton_OnActivate( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="Gamemode1v1_CloseLegendMenu"></a>
### Gamemode1v1_CloseLegendMenu

```
void Gamemode1v1_CloseLegendMenu(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/fs_1v1/settingsmenu.nut`

<a id="GameMode_AboutDialog_AppendDefaultGamemodeFeatureTabs"></a>
### GameMode_AboutDialog_AppendDefaultGamemodeFeatureTabs

```
void GameMode_AboutDialog_AppendDefaultGamemodeFeatureTabs( array<featureTutorialTab> tabs )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/gamemodes_default_about_dialogs.gnut`

<a id="GameMode_AboutDialog_AppendMysteryLegendsTab"></a>
### GameMode_AboutDialog_AppendMysteryLegendsTab

```
void GameMode_AboutDialog_AppendMysteryLegendsTab( array<featureTutorialTab> tabs )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/survival_mystery_legends_about.nut`

<a id="GamemodeSelect_GetModeName"></a>
### GamemodeSelect_GetModeName

```
string GamemodeSelect_GetModeName( string playlistName, int index, string defaultName = "", string currentPlaylistRef = "" )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/panel_gamemode_select_public.nut`

<a id="GameModeSelect_GetPlaylists"></a>
### GameModeSelect_GetPlaylists

```
table<string, string> GameModeSelect_GetPlaylists(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/panel_gamemode_select_public.nut`

<a id="GamemodeSelect_IsEnabled"></a>
### GamemodeSelect_IsEnabled

```
bool GamemodeSelect_IsEnabled(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/gamemode_select.nut`

<a id="GamemodeSelect_JumpToCups"></a>
### GamemodeSelect_JumpToCups

```
void GamemodeSelect_JumpToCups( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/gamemode_select.nut`

<a id="GamemodeSelect_JumpToPublicMatches"></a>
### GamemodeSelect_JumpToPublicMatches

```
void GamemodeSelect_JumpToPublicMatches( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/gamemode_select.nut`

<a id="GameModeSelect_OnPartyChanged"></a>
### GameModeSelect_OnPartyChanged

```
void GameModeSelect_OnPartyChanged(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/panel_gamemode_select_public.nut`

<a id="GamemodeSelect_PlayVideo"></a>
### GamemodeSelect_PlayVideo

```
void GamemodeSelect_PlayVideo( var button, string playlistName )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/panel_gamemode_select_public.nut`

<a id="GamemodeSelect_SetFeaturedSlot"></a>
### GamemodeSelect_SetFeaturedSlot

```
void GamemodeSelect_SetFeaturedSlot( string slot, string modeString = " " )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/panel_gamemode_select_public.nut`

<a id="GamemodeSelect_UpdateSelectButton"></a>
### GamemodeSelect_UpdateSelectButton

```
void GamemodeSelect_UpdateSelectButton( var button, string playlistName, string slot = "", bool isLobbyButton = false )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/panel_gamemode_select_public.nut`

<a id="GamemodeSelectButton_OnActivate"></a>
### GamemodeSelectButton_OnActivate

```
bool GamemodeSelectButton_OnActivate( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="GameplayPanel_GetConVarData"></a>
### GameplayPanel_GetConVarData

```
array<ConVarData> GameplayPanel_GetConVarData(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_hud_options.nut`

<a id="GetActiveLevel"></a>
### GetActiveLevel

```
string GetActiveLevel(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_utility.gnut`

<a id="GetActiveMenu"></a>
### GetActiveMenu

```
var GetActiveMenu(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="GetActiveMenuName"></a>
### GetActiveMenuName

```
string GetActiveMenuName(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="GetActiveOverlay"></a>
### GetActiveOverlay

```
var GetActiveOverlay(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="GetActiveSearchingPlaylist"></a>
### GetActiveSearchingPlaylist

```
string GetActiveSearchingPlaylist(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_matchmaking_overlay.nut`

<a id="GetAllMenuPanels"></a>
### GetAllMenuPanels

```
array<var> GetAllMenuPanels( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="GetAmmoTypeStringForStatsDisplay"></a>
### GetAmmoTypeStringForStatsDisplay

```
string GetAmmoTypeStringForStatsDisplay( LootData weaponData )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/sh_weapon_stat_utility.nut`

<a id="GetBadgeCategoryName"></a>
### GetBadgeCategoryName

```
string GetBadgeCategoryName( ItemFlavor badge )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_banner_badges_v2.nut`

<a id="GetBattlePassRewardHeaderText"></a>
### GetBattlePassRewardHeaderText

```
string GetBattlePassRewardHeaderText( BattlePassReward reward )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="GetBattlePassRewardItemName"></a>
### GetBattlePassRewardItemName

```
string GetBattlePassRewardItemName( BattlePassReward reward )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="GetBPPresaleOfferData"></a>
### GetBPPresaleOfferData

```
bpPresaleOfferData GetBPPresaleOfferData(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_store.nut`

<a id="GetCardPropertyIndex"></a>
### GetCardPropertyIndex

```
int GetCardPropertyIndex(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_character_banners_v2.nut`

<a id="GetCharacterButtonRows"></a>
### GetCharacterButtonRows

```
array< array<var> > GetCharacterButtonRows( array<var> buttons )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/clui_menus.nut`

<a id="GetCharacterButtonRowsByRole"></a>
### GetCharacterButtonRowsByRole

```
array< array<var> > GetCharacterButtonRowsByRole( array<var> buttons, array<ItemFlavor> orderedCharacter )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/clui_menus.nut`

<a id="GetCharacterButtonRowSizes"></a>
### GetCharacterButtonRowSizes

```
array<int> GetCharacterButtonRowSizes( int numButtons )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/clui_menus.nut`

<a id="GetCharacterIconToDisplay"></a>
### GetCharacterIconToDisplay

```
asset GetCharacterIconToDisplay( ItemFlavor flav )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="GetCharacterRoleSize"></a>
### GetCharacterRoleSize

```
array<int> GetCharacterRoleSize( array<ItemFlavor> orderedCharacter )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/clui_menus.nut`

<a id="GetCheatsState"></a>
### GetCheatsState

```
bool GetCheatsState(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_dev.nut`

<a id="GetCrossplaySettingButton"></a>
### GetCrossplaySettingButton

```
var GetCrossplaySettingButton(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_hud_options.nut`

<a id="GetCurrentActiveWeaponCharmSlot"></a>
### GetCurrentActiveWeaponCharmSlot

```
LoadoutEntry GetCurrentActiveWeaponCharmSlot(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_weapon_charms.nut`

<a id="GetCurrentPlaylist_UIRules"></a>
### GetCurrentPlaylist_UIRules

```
string GetCurrentPlaylist_UIRules(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/feature_tutorial.nut`

<a id="GetDialogFlowTablesValueOrPersistence"></a>
### GetDialogFlowTablesValueOrPersistence

```
var GetDialogFlowTablesValueOrPersistence( string persistenceVar, bool useScriptTable = false, float timeBeforeDialogFlowTableValuesAreOutdated = 5.0 )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="GetDownloadedImageAsset"></a>
### GetDownloadedImageAsset

```
asset GetDownloadedImageAsset( string rpakName, string imageName, int dlType, var imageElem = null )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/image_pak_load.nut`

<a id="GetElem"></a>
### GetElem

```
var GetElem( var menu, string name )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menu_utility.nut`

<a id="GetElementsByClassnameForMenus"></a>
### GetElementsByClassnameForMenus

```
array<var> GetElementsByClassnameForMenus( string classname, array menus )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_utility.gnut`

<a id="GetEventLongNameFromTagIcon"></a>
### GetEventLongNameFromTagIcon

```
string GetEventLongNameFromTagIcon( string tagIcon )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/legend_locker_ala_carte.gnut`

<a id="GetEventShortNameFromTagIcon"></a>
### GetEventShortNameFromTagIcon

```
string GetEventShortNameFromTagIcon( string tagIcon )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/legend_locker_ala_carte.gnut`

<a id="GetEventTakeoverPlaylist"></a>
### GetEventTakeoverPlaylist

```
string GetEventTakeoverPlaylist(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_lobby_playlist_utility.nut`

<a id="GetFormattedFloatByType"></a>
### GetFormattedFloatByType

```
string GetFormattedFloatByType( float value, int numericType )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_utility.gnut`

<a id="GetFormattedIntByType"></a>
### GetFormattedIntByType

```
string GetFormattedIntByType( int value, int numericType )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_utility.gnut`

<a id="GetFriendGridRowOrColumnCount"></a>
### GetFriendGridRowOrColumnCount

```
int GetFriendGridRowOrColumnCount( bool getRows )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_social.nut`

<a id="GetGamemodeSelectorPlaylist"></a>
### GetGamemodeSelectorPlaylist

```
string GetGamemodeSelectorPlaylist(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="GetGamepadButtonLayoutIndex"></a>
### GetGamepadButtonLayoutIndex

```
int GetGamepadButtonLayoutIndex(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_gamepad_layout.nut`

<a id="GetGamepadButtonLayoutName"></a>
### GetGamepadButtonLayoutName

```
string GetGamepadButtonLayoutName(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_gamepad_layout.nut`

<a id="GetGroundItemCount"></a>
### GetGroundItemCount

```
int GetGroundItemCount( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_survival_quick_inventory_v2.nut`

<a id="GetIntroAudioEvent"></a>
### GetIntroAudioEvent

```
string GetIntroAudioEvent(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_play_video.nut`

<a id="GetIntroVideo"></a>
### GetIntroVideo

```
string GetIntroVideo(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_play_video.nut`

<a id="GetInventoryColumns"></a>
### GetInventoryColumns

```
int GetInventoryColumns(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_survival_quick_inventory_v2.nut`

<a id="GetInventoryItemCount"></a>
### GetInventoryItemCount

```
int GetInventoryItemCount( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_survival_quick_inventory_v2.nut`

<a id="GetInventoryRows"></a>
### GetInventoryRows

```
int GetInventoryRows(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_survival_quick_inventory_v2.nut`

<a id="GetLastMenuNavDirection"></a>
### GetLastMenuNavDirection

```
bool GetLastMenuNavDirection(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="GetLaunchingState"></a>
### GetLaunchingState

```
int GetLaunchingState(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_main.nut`

<a id="GetLimitedTimeApexPacksOffers"></a>
### GetLimitedTimeApexPacksOffers

```
array<GRXScriptOffer> ornull GetLimitedTimeApexPacksOffers(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_store.nut`

<a id="GetLoadingOrActiveLevel"></a>
### GetLoadingOrActiveLevel

```
string GetLoadingOrActiveLevel(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_utility.gnut`

<a id="GetLoadscreenPreviewBox"></a>
### GetLoadscreenPreviewBox

```
var GetLoadscreenPreviewBox(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="GetLobbyChatBox"></a>
### GetLobbyChatBox

```
var GetLobbyChatBox(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="GetLobbyMenuOpenedTime"></a>
### GetLobbyMenuOpenedTime

```
float GetLobbyMenuOpenedTime(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_lobby.nut`

<a id="GetLootTickPurchaseOffers"></a>
### GetLootTickPurchaseOffers

```
array<GRXScriptOffer> ornull GetLootTickPurchaseOffers(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_store.nut`

<a id="GetMapImageForMapName"></a>
### GetMapImageForMapName

```
asset GetMapImageForMapName( string mapName )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menu_utility.nut`

<a id="GetMenu"></a>
### GetMenu

```
var GetMenu( string menuName )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="GetMenuActiveTabIndex"></a>
### GetMenuActiveTabIndex

```
int GetMenuActiveTabIndex( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="GetMenuDef"></a>
### GetMenuDef

```
MenuDef GetMenuDef( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_utility.gnut`

<a id="GetMenuNumTabs"></a>
### GetMenuNumTabs

```
int GetMenuNumTabs( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="GetMenuTabBodyPanels"></a>
### GetMenuTabBodyPanels

```
array<var> GetMenuTabBodyPanels( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="GetMenuVarBool"></a>
### GetMenuVarBool

```
bool GetMenuVarBool( string varName )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="GetMenuVarInt"></a>
### GetMenuVarInt

```
int GetMenuVarInt( string varName )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="GetMenuVarVar"></a>
### GetMenuVarVar

```
var GetMenuVarVar( string varName )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="GetModeSelectButton"></a>
### GetModeSelectButton

```
var GetModeSelectButton(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="GetPackInfoToolTip"></a>
### GetPackInfoToolTip

```
ToolTipData GetPackInfoToolTip( int ownedPacks )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/mini_promo.nut`

<a id="GetPanel"></a>
### GetPanel

```
var GetPanel( string panelName )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="GetPanelElementsByClassname"></a>
### GetPanelElementsByClassname

```
array<var> GetPanelElementsByClassname( var panel, string className )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_utility.gnut`

<a id="GetPanelTabs"></a>
### GetPanelTabs

```
array<TabDef> GetPanelTabs( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="GetPanelTabTitle"></a>
### GetPanelTabTitle

```
string GetPanelTabTitle( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_utility.gnut`

<a id="GetPCBlockKey"></a>
### GetPCBlockKey

```
int GetPCBlockKey(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_utility.gnut`

<a id="GetPCReportKey"></a>
### GetPCReportKey

```
int GetPCReportKey(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_utility.gnut`

<a id="GetPlaylist_UIRules"></a>
### GetPlaylist_UIRules

```
string GetPlaylist_UIRules( string playlist )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/feature_tutorial.nut`

<a id="GetProfileString"></a>
### GetProfileString

```
string GetProfileString(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_social.nut`

<a id="GetProgressionTray"></a>
### GetProgressionTray

```
var GetProgressionTray(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/progression_tray.nut`

<a id="GetPromoImage"></a>
### GetPromoImage

```
asset GetPromoImage( string identifier )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_promo_data.nut`

<a id="GetSeasonNumberFromTagIcon"></a>
### GetSeasonNumberFromTagIcon

```
int GetSeasonNumberFromTagIcon( string tagIcon )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/legend_locker_ala_carte.gnut`

<a id="GetSeasonStyle"></a>
### GetSeasonStyle

```
SeasonStyleData GetSeasonStyle(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_season_style.gnut`

<a id="GetSingleElementByClassname"></a>
### GetSingleElementByClassname

```
var GetSingleElementByClassname( var menu, string classname )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_utility.gnut`

<a id="GetStatRefsByAttachmentStyle"></a>
### GetStatRefsByAttachmentStyle

```
array<string> GetStatRefsByAttachmentStyle( string attachStyle )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/sh_weapon_stat_utility.nut`

<a id="GetStringForWeaponRange"></a>
### GetStringForWeaponRange

```
string GetStringForWeaponRange( LootData weaponData )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/sh_weapon_stat_utility.nut`

<a id="GetTabBodyParent"></a>
### GetTabBodyParent

```
TabData GetTabBodyParent( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="GetTabDataForPanel"></a>
### GetTabDataForPanel

```
TabData GetTabDataForPanel( var element, bool validate = true )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="GetTabForTabButton"></a>
### GetTabForTabButton

```
TabDef GetTabForTabButton( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="GetTagIconStringFromItemFlavor"></a>
### GetTagIconStringFromItemFlavor

```
string GetTagIconStringFromItemFlavor( ItemFlavor itemFlav )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/legend_locker_ala_carte.gnut`

<a id="GetTopLevelCustomizeContext"></a>
### GetTopLevelCustomizeContext

```
ItemFlavor GetTopLevelCustomizeContext(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="GetTopNonDialogMenu"></a>
### GetTopNonDialogMenu

```
var GetTopNonDialogMenu(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="GetTrackerUIContext"></a>
### GetTrackerUIContext

```
int GetTrackerUIContext(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_banner_trackers_v2.nut`

<a id="GetUIDHex"></a>
### GetUIDHex

```
string GetUIDHex(  )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/clui_minimap_coords.nut`

<a id="GetUIMapName"></a>
### GetUIMapName

```
string GetUIMapName( string map )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_common.nut`

<a id="GetUIPlaylistName"></a>
### GetUIPlaylistName

```
string GetUIPlaylistName( string playlist )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_common.nut`
- Display names for server rows

<a id="GetUserSignInState"></a>
### GetUserSignInState

```
int GetUserSignInState(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_main.nut`

<a id="GetXScale"></a>
### GetXScale

```
float GetXScale(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menu_utility.nut`

<a id="GetYScale"></a>
### GetYScale

```
float GetYScale(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menu_utility.nut`

<a id="GiftingDialog_UpdateEligibilityInformation"></a>
### GiftingDialog_UpdateEligibilityInformation

```
void GiftingDialog_UpdateEligibilityInformation( GRXGetOfferInfo offerInfo )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/gift_friend_dialog.nut`

<a id="GiftingDialog_UpdatePriceInformation"></a>
### GiftingDialog_UpdatePriceInformation

```
void GiftingDialog_UpdatePriceInformation(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/gift_friend_dialog.nut`

<a id="GoldenHorse_PopulateAboutText"></a>
### GoldenHorse_PopulateAboutText

```
array< featureTutorialTab > GoldenHorse_PopulateAboutText(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/golden_horse_about.nut`

<a id="GridBackgroundElement"></a>
### GridBackgroundElement

```
struct GridBackgroundElement
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/_grid_panel.gnut`

```
var element
int scaleMode = eGridBackgroundScaleMode.STRETCH
float rotation = 0.0
vector imageSize = <0, 0, 0>
vector vguiElementSize = <0, 0, 0>
int paddingTop = 0
int paddingBottom = 0
int paddingLeft = 0
int paddingRight = 0
```

<a id="GridPanel_GetButtonForElementNumber"></a>
### GridPanel_GetButtonForElementNumber

```
var GridPanel_GetButtonForElementNumber( var panel, int elemNum )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_grid_panel.gnut`

<a id="GridPanel_GetButtonVisibility"></a>
### GridPanel_GetButtonVisibility

```
bool GridPanel_GetButtonVisibility( var panel, var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_grid_panel.gnut`

<a id="GridPanel_GetPanelHeight"></a>
### GridPanel_GetPanelHeight

```
int GridPanel_GetPanelHeight( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_grid_panel.gnut`

<a id="GridPanel_GetPanelWidth"></a>
### GridPanel_GetPanelWidth

```
int GridPanel_GetPanelWidth( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_grid_panel.gnut`

<a id="GridPanel_Init"></a>
### GridPanel_Init

```
void GridPanel_Init( var panel, int numRows, int numCols, void functionref( var panel, var button, int index ) bindCallback, int functionref( var panel ) itemCountCallback, void functionref( var button ) buttonInitCallback, bool ignoreLayout = false, bool dividersEnabled = false )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_grid_panel.gnut`

<a id="GridPanel_InitStatic"></a>
### GridPanel_InitStatic

```
void GridPanel_InitStatic( var panel, int tileWidth, int tileHeight )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_grid_panel.gnut`

<a id="GridPanel_IsGridButton"></a>
### GridPanel_IsGridButton

```
bool GridPanel_IsGridButton( var panel, var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_grid_panel.gnut`

<a id="GridPanel_Refresh"></a>
### GridPanel_Refresh

```
void GridPanel_Refresh( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_grid_panel.gnut`

<a id="GridPanel_RefreshAndUpdateRowsAndColumns"></a>
### GridPanel_RefreshAndUpdateRowsAndColumns

```
void GridPanel_RefreshAndUpdateRowsAndColumns( var panel, int numRows, int numCols )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_grid_panel.gnut`

<a id="GridPanel_RegisterGridBackgroundElement"></a>
### GridPanel_RegisterGridBackgroundElement

```
void GridPanel_RegisterGridBackgroundElement( var panel, var gridBackgroundElement, int scaleMode = eGridBackgroundScaleMode.STRETCH, float rotation = 0.0, vector imageSize = <0, 0, 0> )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_grid_panel.gnut`

<a id="GridPanel_RegisterGridBackgroundElementWithStruct"></a>
### GridPanel_RegisterGridBackgroundElementWithStruct

```
void GridPanel_RegisterGridBackgroundElementWithStruct( var panel, var gridBackgroundElement, GridBackgroundElement backgroundElement )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_grid_panel.gnut`

<a id="GridPanel_SetButtonHandler"></a>
### GridPanel_SetButtonHandler

```
void GridPanel_SetButtonHandler( var panel, int eventType, void functionref( var panel, var button, int index ) eventCallback )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_grid_panel.gnut`

<a id="GridPanel_SetCommandHandler"></a>
### GridPanel_SetCommandHandler

```
void GridPanel_SetCommandHandler( var panel, void functionref( var panel, var button, int index, string command ) commandHandler )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_grid_panel.gnut`

<a id="GridPanel_SetDividerVisibility"></a>
### GridPanel_SetDividerVisibility

```
void GridPanel_SetDividerVisibility( var panel, bool dividersEnabled )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_grid_panel.gnut`

<a id="GridPanel_SetEnabled"></a>
### GridPanel_SetEnabled

```
void GridPanel_SetEnabled( var panel, bool state )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_grid_panel.gnut`

<a id="GridPanel_SetFillDirection"></a>
### GridPanel_SetFillDirection

```
void GridPanel_SetFillDirection( var panel, int fillDirection )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_grid_panel.gnut`

<a id="GridPanel_SetKeyPressHandler"></a>
### GridPanel_SetKeyPressHandler

```
void GridPanel_SetKeyPressHandler( var panel, bool functionref( var panel, var button, int position, int keyId, bool isDown ) keyPressHandler )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_grid_panel.gnut`

<a id="GridPanel_SetNavUp"></a>
### GridPanel_SetNavUp

```
void GridPanel_SetNavUp( var panel, var navUpElement, int singleColumn = -1 )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_grid_panel.gnut`

<a id="GridPanel_SetPadding"></a>
### GridPanel_SetPadding

```
void GridPanel_SetPadding( var panel, int paddingTop, int paddingBottom, int paddingLeft, int paddingRight )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_grid_panel.gnut`

<a id="GridPanel_SetSpacing"></a>
### GridPanel_SetSpacing

```
void GridPanel_SetSpacing( var panel, int paddingHorz, int paddingVert )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_grid_panel.gnut`

<a id="GridPanel_UpdateRowsAndColumns"></a>
### GridPanel_UpdateRowsAndColumns

```
void GridPanel_UpdateRowsAndColumns( var panel, int numRows, int numCols )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_grid_panel.gnut`

<a id="GridPanelInit"></a>
### GridPanelInit

```
void GridPanelInit(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_grid_panel.gnut`

<a id="GunGame_PopulateAboutText"></a>
### GunGame_PopulateAboutText

```
array< featureTutorialTab > GunGame_PopulateAboutText(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/freedm_about.nut`

<a id="HandleLockedMenuItem"></a>
### HandleLockedMenuItem

```
bool HandleLockedMenuItem( var menu, var button, bool hideTip = false )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_utility.gnut`

<a id="HandleViewProfileSquadPlayer"></a>
### HandleViewProfileSquadPlayer

```
void HandleViewProfileSquadPlayer( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_squad.nut`

<a id="HasActiveLobbyPopup"></a>
### HasActiveLobbyPopup

```
bool HasActiveLobbyPopup(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_lobby.nut`

<a id="HasCallback_OnPartyMemberAdded"></a>
### HasCallback_OnPartyMemberAdded

```
bool HasCallback_OnPartyMemberAdded( void functionref() callbackFunc )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="HasCallback_OnPartyMemberRemoved"></a>
### HasCallback_OnPartyMemberRemoved

```
bool HasCallback_OnPartyMemberRemoved( void functionref() callbackFunc )
```
- kind script; VM SERVER, UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="HasCallback_UserInfoUpdated"></a>
### HasCallback_UserInfoUpdated

```
bool HasCallback_UserInfoUpdated( void functionref( string, string ) callbackFunc )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="HasEquippableSkydiveEmotes"></a>
### HasEquippableSkydiveEmotes

```
bool HasEquippableSkydiveEmotes(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_skydive_emotes.nut`

<a id="HasEventTakeOverActive"></a>
### HasEventTakeOverActive

```
bool HasEventTakeOverActive(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_lobby_playlist_utility.nut`

<a id="HasGamemodeSelector"></a>
### HasGamemodeSelector

```
bool HasGamemodeSelector(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="HasLocalPlayerCompletedNewPlayerOrientation"></a>
### HasLocalPlayerCompletedNewPlayerOrientation

```
bool HasLocalPlayerCompletedNewPlayerOrientation(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_lobby_playlist_utility.nut`

<a id="HasLocalPlayerCompletedTraining"></a>
### HasLocalPlayerCompletedTraining

```
bool HasLocalPlayerCompletedTraining(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_lobby_playlist_utility.nut`

<a id="HasSeasonalVideo"></a>
### HasSeasonalVideo

```
bool HasSeasonalVideo(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_main.nut`

<a id="HideElementsByClassname"></a>
### HideElementsByClassname

```
void HideElementsByClassname( var menu, string className )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menu_utility.nut`

<a id="HidePanel"></a>
### HidePanel

```
void HidePanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="HidePanelInternal"></a>
### HidePanelInternal

```
void HidePanelInternal( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="HideRespawnOverlay"></a>
### HideRespawnOverlay

```
void HideRespawnOverlay(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_respawn_overlay.nut`

<a id="HideScoreboardTransition"></a>
### HideScoreboardTransition

```
void HideScoreboardTransition(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_scoreboard_transition.nut`

<a id="HideVisibleTabBodies"></a>
### HideVisibleTabBodies

```
void HideVisibleTabBodies( TabData tabData )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="Highlight_HUD"></a>
### Highlight_HUD

```
void Highlight_HUD( int highlight, float duration = HIGHLIGHT_DURATION, float speed = HIGHLIGHT_SPEED )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/training_modals_ui_manager.nut`

<a id="HSV"></a>
### HSV

```
struct HSV
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/ui_vscript.gnut`

```
float hue
float saturation
float value
```

<a id="Hud_ClearAllToolTips"></a>
### Hud_ClearAllToolTips

```
void Hud_ClearAllToolTips(  )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/sh_tooltips.nut`

<a id="Hud_ClearToolTipData"></a>
### Hud_ClearToolTipData

```
void Hud_ClearToolTipData( var element )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/sh_tooltips.nut`

<a id="Hud_GetToolTipData"></a>
### Hud_GetToolTipData

```
ToolTipData Hud_GetToolTipData( var element )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/sh_tooltips.nut`

<a id="Hud_GetValueForKey"></a>
### Hud_GetValueForKey

```
var Hud_GetValueForKey( var element, string keyName )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menu_utility.nut`

<a id="Hud_HasToolTipData"></a>
### Hud_HasToolTipData

```
bool Hud_HasToolTipData( var element )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/sh_tooltips.nut`

<a id="Hud_Hide_UpdateRuiArg"></a>
### Hud_Hide_UpdateRuiArg

```
void Hud_Hide_UpdateRuiArg( var elem )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_utility.gnut`

<a id="Hud_SetKeyValue"></a>
### Hud_SetKeyValue

```
void Hud_SetKeyValue( var element, string keyName, var value )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menu_utility.nut`

<a id="Hud_SetToolTipData"></a>
### Hud_SetToolTipData

```
void Hud_SetToolTipData( var element, ToolTipData toolTipData )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/sh_tooltips.nut`

<a id="Hud_Show_UpdateRuiArg"></a>
### Hud_Show_UpdateRuiArg

```
void Hud_Show_UpdateRuiArg( var elem )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_utility.gnut`

<a id="HudElem_SetChildRuiArg"></a>
### HudElem_SetChildRuiArg

```
void HudElem_SetChildRuiArg( var elem, var childName, string argName, var argVal, int ruiArgType = -1 )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_utility.gnut`

<a id="HudElem_SetRuiArgIfExists"></a>
### HudElem_SetRuiArgIfExists

```
void HudElem_SetRuiArgIfExists( var elem, string argName, var argVal, int ruiArgType = -1 )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_utility.gnut`

<a id="ImagePakLoad_OnLevelShutdown"></a>
### ImagePakLoad_OnLevelShutdown

```
void ImagePakLoad_OnLevelShutdown(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/image_pak_load.nut`

<a id="ImagePakLoad_UIScriptResetComplete"></a>
### ImagePakLoad_UIScriptResetComplete

```
void ImagePakLoad_UIScriptResetComplete(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/image_pak_load.nut`

<a id="IncrementNumDialogFlowDialogsDisplayed"></a>
### IncrementNumDialogFlowDialogsDisplayed

```
void IncrementNumDialogFlowDialogsDisplayed(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="Init_1v1_SettingsMenu"></a>
### Init_1v1_SettingsMenu

```
void Init_1v1_SettingsMenu( var newMenuArg )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/fs_1v1/settingsmenu.nut`

<a id="Init_LeaderboardScrollPanel"></a>
### Init_LeaderboardScrollPanel

```
void Init_LeaderboardScrollPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/FlowstateLeaderboard/leaderboard.nut`

<a id="InitAccessibilityDialog"></a>
### InitAccessibilityDialog

```
void InitAccessibilityDialog( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_accessibility_dialog.nut`

<a id="InitActionBlocksMenu"></a>
### InitActionBlocksMenu

```
void InitActionBlocksMenu(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_action_blocks.nut`

<a id="InitADSAdvancedControlsMenuConsole"></a>
### InitADSAdvancedControlsMenuConsole

```
void InitADSAdvancedControlsMenuConsole( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_controls_ads_advanced_console.nut`

<a id="InitADSAdvancedControlsPanelConsole"></a>
### InitADSAdvancedControlsPanelConsole

```
void InitADSAdvancedControlsPanelConsole( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_controls_ads_advanced_console.nut`

<a id="InitADSControlsMenuConsole"></a>
### InitADSControlsMenuConsole

```
void InitADSControlsMenuConsole( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_controls_ads_console.nut`

<a id="InitADSControlsMenuNX2"></a>
### InitADSControlsMenuNX2

```
void InitADSControlsMenuNX2( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_controls_ads_nx2.nut`

<a id="InitADSControlsMenuPC"></a>
### InitADSControlsMenuPC

```
void InitADSControlsMenuPC( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_controls_ads_pc.nut`

<a id="InitADSControlsPanelConsole"></a>
### InitADSControlsPanelConsole

```
void InitADSControlsPanelConsole( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_controls_ads_console.nut`

<a id="InitADSControlsPanelNX2"></a>
### InitADSControlsPanelNX2

```
void InitADSControlsPanelNX2( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_controls_ads_nx2.nut`

<a id="InitADSControlsPanelPC"></a>
### InitADSControlsPanelPC

```
void InitADSControlsPanelPC( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_controls_ads_pc.nut`

<a id="InitADSMotionControlsMenuConsole"></a>
### InitADSMotionControlsMenuConsole

```
void InitADSMotionControlsMenuConsole( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_controls_ads_motion.nut`

<a id="InitADSMotionControlsPanelConsole"></a>
### InitADSMotionControlsPanelConsole

```
void InitADSMotionControlsPanelConsole( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_controls_ads_motion.nut`

<a id="InitAdvancedLookControlsPanel"></a>
### InitAdvancedLookControlsPanel

```
void InitAdvancedLookControlsPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_controls_advanced_look.nut`

<a id="InitAllChallengesMenu"></a>
### InitAllChallengesMenu

```
void InitAllChallengesMenu( var newMenuArg )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_challenges.nut`

<a id="InitAllChallengesPanel"></a>
### InitAllChallengesPanel

```
void InitAllChallengesPanel( var panel, bool isInventory )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_challenges.nut`

<a id="InitApexPackDisclosureDialogContentPanel"></a>
### InitApexPackDisclosureDialogContentPanel

```
void InitApexPackDisclosureDialogContentPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/confirm_purchase.nut`

<a id="InitAppUpgradeDialog"></a>
### InitAppUpgradeDialog

```
void InitAppUpgradeDialog( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_appupgrade.nut`

<a id="InitArenasBuyMenu"></a>
### InitArenasBuyMenu

```
void InitArenasBuyMenu( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_arenas_buy.nut`

<a id="InitArenasPostRoundSummary"></a>
### InitArenasPostRoundSummary

```
void InitArenasPostRoundSummary( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_arenas_post_round_summary.nut`

<a id="InitArenasRankedInfoMenu"></a>
### InitArenasRankedInfoMenu

```
void InitArenasRankedInfoMenu( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_arenas_ranked_info.nut`

<a id="InitArenasRankedScoreBarRui"></a>
### InitArenasRankedScoreBarRui

```
void InitArenasRankedScoreBarRui( var rui, int score, int ladderPosition )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_arenas_ranked_info.nut`

<a id="InitArenasSelectOpticDialog"></a>
### InitArenasSelectOpticDialog

```
void InitArenasSelectOpticDialog( var newMenuArg )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/arenas_select_optic.nut`

<a id="InitArmoryPanel"></a>
### InitArmoryPanel

```
void InitArmoryPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_armory.nut`

<a id="InitArtifactsInspectMenu"></a>
### InitArtifactsInspectMenu

```
void InitArtifactsInspectMenu( var newMenuArg )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_artifacts_inspect.nut`

<a id="InitAudioTweakMenu"></a>
### InitAudioTweakMenu

```
void InitAudioTweakMenu( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_sound.nut`

<a id="InitAudioTweakPanel"></a>
### InitAudioTweakPanel

```
void InitAudioTweakPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_sound.nut`

<a id="InitBattlePassLights"></a>
### InitBattlePassLights

```
void InitBattlePassLights(  )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="InitBattlepassMilestoneMenu"></a>
### InitBattlepassMilestoneMenu

```
void InitBattlepassMilestoneMenu( var newMenuArg )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_battlepass_milestone.nut`

<a id="InitBattlepassPanel"></a>
### InitBattlepassPanel

```
void InitBattlepassPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="InitBattlepassPurchaseDialog"></a>
### InitBattlepassPurchaseDialog

```
void InitBattlepassPurchaseDialog( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/confirm_purchase.nut`

<a id="InitBotRoyaleSettingsGeneralPanel"></a>
### InitBotRoyaleSettingsGeneralPanel

```
void InitBotRoyaleSettingsGeneralPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_bot_royale_settings_general.nut`

<a id="InitBotRoyaleSettingsPanel"></a>
### InitBotRoyaleSettingsPanel

```
void InitBotRoyaleSettingsPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_bot_royale_settings.nut`

<a id="InitBridgeConnectDialog"></a>
### InitBridgeConnectDialog

```
void InitBridgeConnectDialog( var newMenuArg )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_bridge_connect.nut`

<a id="InitCardBadgesPanel"></a>
### InitCardBadgesPanel

```
void InitCardBadgesPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_banner_badges_v2.nut`

<a id="InitCardFramesPanel"></a>
### InitCardFramesPanel

```
void InitCardFramesPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_banner_frames.nut`

<a id="InitCardPosesPanel"></a>
### InitCardPosesPanel

```
void InitCardPosesPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_banner_poses.nut`

<a id="InitCardTrackersPanel"></a>
### InitCardTrackersPanel

```
void InitCardTrackersPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_banner_trackers_v2.nut`

<a id="InitCategoryWeaponPanel"></a>
### InitCategoryWeaponPanel

```
void InitCategoryWeaponPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_category_weapon.nut`

<a id="InitCharacterAbilitiesPanel"></a>
### InitCharacterAbilitiesPanel

```
void InitCharacterAbilitiesPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_character_abilities.nut`

<a id="InitCharacterAnimationsPanel"></a>
### InitCharacterAnimationsPanel

```
void InitCharacterAnimationsPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_character_animations.nut`

<a id="InitCharacterCardsPanel"></a>
### InitCharacterCardsPanel

```
void InitCharacterCardsPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_character_banners_v2.nut`

<a id="InitCharacterDetailsPanel"></a>
### InitCharacterDetailsPanel

```
void InitCharacterDetailsPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_survival_quick_inventory_v2.nut`

<a id="InitCharacterEmotesPanel"></a>
### InitCharacterEmotesPanel

```
void InitCharacterEmotesPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_character_emotes.nut`

<a id="InitCharacterExecutionsPanel"></a>
### InitCharacterExecutionsPanel

```
void InitCharacterExecutionsPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_character_executions.nut`

<a id="InitCharacterQuipsPanel"></a>
### InitCharacterQuipsPanel

```
void InitCharacterQuipsPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_character_quips.nut`

<a id="InitCharacterRolesPanel"></a>
### InitCharacterRolesPanel

```
void InitCharacterRolesPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_character_roles.nut`

<a id="InitCharacterSkillsDialog"></a>
### InitCharacterSkillsDialog

```
void InitCharacterSkillsDialog( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/character_skills.nut`

<a id="InitCharacterSkinsPanelV2"></a>
### InitCharacterSkinsPanelV2

```
void InitCharacterSkinsPanelV2( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_character_skins_v2.nut`

<a id="InitCharactersPanel"></a>
### InitCharactersPanel

```
void InitCharactersPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_characters.nut`

<a id="InitCodeRedemptionDialog"></a>
### InitCodeRedemptionDialog

```
void InitCodeRedemptionDialog( var newMenuArg )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/code_redemption.nut`

<a id="InitComicReaderMenu"></a>
### InitComicReaderMenu

```
void InitComicReaderMenu( var newMenuArg )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_comic_reader.nut`

<a id="InitCompactUIRankedInfoMoreMenu"></a>
### InitCompactUIRankedInfoMoreMenu

```
void InitCompactUIRankedInfoMoreMenu( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_ranked_info_more.nut`

<a id="InitConfirmDialog"></a>
### InitConfirmDialog

```
void InitConfirmDialog( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/confirm_dialog.nut`

<a id="InitConfirmExitToDesktopDialog"></a>
### InitConfirmExitToDesktopDialog

```
void InitConfirmExitToDesktopDialog( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/confirm_exit_to_desktop.nut`

<a id="InitConfirmKeepVideoChangesDialog"></a>
### InitConfirmKeepVideoChangesDialog

```
void InitConfirmKeepVideoChangesDialog( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/confirm_keep_video_changes.nut`

<a id="InitConfirmLeaveMatchDialog"></a>
### InitConfirmLeaveMatchDialog

```
void InitConfirmLeaveMatchDialog( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/confirm_leave_match.nut`

<a id="InitConfirmMultiPackBundlePurchaseDialog"></a>
### InitConfirmMultiPackBundlePurchaseDialog

```
void InitConfirmMultiPackBundlePurchaseDialog( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/confirm_purchase.nut`

<a id="InitConfirmPackBundlePurchaseDialog"></a>
### InitConfirmPackBundlePurchaseDialog

```
void InitConfirmPackBundlePurchaseDialog( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/confirm_purchase.nut`

<a id="InitConfirmPackPurchaseDialog"></a>
### InitConfirmPackPurchaseDialog

```
void InitConfirmPackPurchaseDialog( var newMenuArg )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/confirm_purchase.nut`

<a id="InitConfirmPurchaseDialog"></a>
### InitConfirmPurchaseDialog

```
void InitConfirmPurchaseDialog( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/confirm_purchase.nut`

<a id="InitConsumableStickersPanel"></a>
### InitConsumableStickersPanel

```
void InitConsumableStickersPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_consumable_stickers.nut`

<a id="InitControlsAdvancedLookMenu"></a>
### InitControlsAdvancedLookMenu

```
void InitControlsAdvancedLookMenu( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_controls_advanced_look.nut`

<a id="InitControlsGamepadPanel"></a>
### InitControlsGamepadPanel

```
void InitControlsGamepadPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_controls_gamepad.nut`

<a id="InitControlSpawnMenu"></a>
### InitControlSpawnMenu

```
void InitControlSpawnMenu( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_control_respawn_menu.nut`

<a id="InitControlsPCPanel"></a>
### InitControlsPCPanel

```
void InitControlsPCPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_controls_pc.nut`

<a id="InitControlsPCPanelForCode"></a>
### InitControlsPCPanelForCode

```
void InitControlsPCPanelForCode( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_controls_pc.nut`

<a id="InitCreatePanel"></a>
### InitCreatePanel

```
void InitCreatePanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_create.nut`

<a id="InitCreditPanel"></a>
### InitCreditPanel

```
void InitCreditPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_credits.nut`

<a id="InitCrossProgressionDialog"></a>
### InitCrossProgressionDialog

```
void InitCrossProgressionDialog( var newMenuArg )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/cross_progression_dialog.nut`

<a id="InitCustomizeCharacterMenu"></a>
### InitCustomizeCharacterMenu

```
void InitCustomizeCharacterMenu( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_customize_character.nut`

<a id="InitCustomizeConsumablesMenu"></a>
### InitCustomizeConsumablesMenu

```
void InitCustomizeConsumablesMenu( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_customize_consumables.nut`

<a id="InitCustomizeWeaponMenu"></a>
### InitCustomizeWeaponMenu

```
void InitCustomizeWeaponMenu( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_customize_weapon.nut`

<a id="InitCustomMatchDashboardMenu"></a>
### InitCustomMatchDashboardMenu

```
void InitCustomMatchDashboardMenu( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_custom_match_dashboard.nut`

<a id="InitCustomMatchKickPlayersDialog"></a>
### InitCustomMatchKickPlayersDialog

```
void InitCustomMatchKickPlayersDialog( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialog_custom_match_kick_players.nut`

<a id="InitCustomMatchLobbyPanel"></a>
### InitCustomMatchLobbyPanel

```
void InitCustomMatchLobbyPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_custom_match_lobby.nut`

<a id="InitCustomMatchLobbyRosterPanel"></a>
### InitCustomMatchLobbyRosterPanel

```
void InitCustomMatchLobbyRosterPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_custom_match_lobby_roster.nut`

<a id="InitCustomMatchMapSelectPanel"></a>
### InitCustomMatchMapSelectPanel

```
void InitCustomMatchMapSelectPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_custom_match_map_select.nut`

<a id="InitCustomMatchModeSelectPanel"></a>
### InitCustomMatchModeSelectPanel

```
void InitCustomMatchModeSelectPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_custom_match_mode_select.nut`

<a id="InitCustomMatchOptionsSelectPanel"></a>
### InitCustomMatchOptionsSelectPanel

```
void InitCustomMatchOptionsSelectPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_custom_match_options_select.nut`

<a id="InitCustomMatchPanelFooter"></a>
### InitCustomMatchPanelFooter

```
void InitCustomMatchPanelFooter( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_custom_match_lobby.nut`

<a id="InitCustomMatchScrollableSettingsInternalPanel"></a>
### InitCustomMatchScrollableSettingsInternalPanel

```
void InitCustomMatchScrollableSettingsInternalPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialog_custom_match_settings.nut`

<a id="InitCustomMatchScrollableSettingsPanel"></a>
### InitCustomMatchScrollableSettingsPanel

```
void InitCustomMatchScrollableSettingsPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialog_custom_match_settings.nut`

<a id="InitCustomMatchSettingsListPanel"></a>
### InitCustomMatchSettingsListPanel

```
void InitCustomMatchSettingsListPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialog_custom_match_settings.nut`

<a id="InitCustomMatchSettingsPanel"></a>
### InitCustomMatchSettingsPanel

```
void InitCustomMatchSettingsPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialog_custom_match_settings.nut`

<a id="InitCustomMatchShareTokenPanel"></a>
### InitCustomMatchShareTokenPanel

```
void InitCustomMatchShareTokenPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_custom_match_token_share.nut`

<a id="InitCustomMatchSummaryPanel"></a>
### InitCustomMatchSummaryPanel

```
void InitCustomMatchSummaryPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_custom_match_summary.nut`

<a id="InitDataCenterDialogMenu"></a>
### InitDataCenterDialogMenu

```
void InitDataCenterDialogMenu( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_dialog.nut`

<a id="InitDeathBoxListPanel"></a>
### InitDeathBoxListPanel

```
DeathBoxListPanelData InitDeathBoxListPanel( var panel, var scrollbar, void functionref( var button ) buttonInitCallback )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/_death_box_list_panel.gnut`

<a id="InitDeathScreenAboutPanel"></a>
### InitDeathScreenAboutPanel

```
void InitDeathScreenAboutPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_death_screen_about.nut`

<a id="InitDeathScreenKillreplayPanel"></a>
### InitDeathScreenKillreplayPanel

```
void InitDeathScreenKillreplayPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_death_screen_killreplay.nut`

<a id="InitDeathScreenMenu"></a>
### InitDeathScreenMenu

```
void InitDeathScreenMenu( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_death_screen.nut`

<a id="InitDeathScreenPanelFooter"></a>
### InitDeathScreenPanelFooter

```
void InitDeathScreenPanelFooter( var panel, int panelID, bool isLobbyVersion = false )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_death_screen.nut`

<a id="InitDeathScreenRecapPanel"></a>
### InitDeathScreenRecapPanel

```
void InitDeathScreenRecapPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_death_screen_recap.nut`

<a id="InitDeathScreenSpectatePanel"></a>
### InitDeathScreenSpectatePanel

```
void InitDeathScreenSpectatePanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_death_screen_spectate.nut`

<a id="InitDeathScreenSquadSummaryPanel"></a>
### InitDeathScreenSquadSummaryPanel

```
void InitDeathScreenSquadSummaryPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_death_screen_squad_summary.nut`

<a id="InitDeathScreenTabAbout"></a>
### InitDeathScreenTabAbout

```
void InitDeathScreenTabAbout( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_death_screen.nut`

<a id="InitDeathScreenTabLive"></a>
### InitDeathScreenTabLive

```
void InitDeathScreenTabLive( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_death_screen.nut`

<a id="InitDeathScreenTabSummary"></a>
### InitDeathScreenTabSummary

```
void InitDeathScreenTabSummary( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_death_screen.nut`

<a id="InitDemoControlsMenu"></a>
### InitDemoControlsMenu

```
void InitDemoControlsMenu( var newMenuArg )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_demo_controls.nut`

<a id="InitDevMenu"></a>
### InitDevMenu

```
void InitDevMenu( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_dev.nut`

<a id="InitDialogCommon"></a>
### InitDialogCommon

```
void InitDialogCommon( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_dialog.nut`

<a id="InitDialogMenu"></a>
### InitDialogMenu

```
void InitDialogMenu( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_dialog.nut`

<a id="InitDownloadAoCNoticeDialog"></a>
### InitDownloadAoCNoticeDialog

```
void InitDownloadAoCNoticeDialog( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/download_aoc_notice.nut`

<a id="InitEmotesPanel"></a>
### InitEmotesPanel

```
void InitEmotesPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_equippable_quips_v2.nut`

<a id="InitErrorDialog"></a>
### InitErrorDialog

```
void InitErrorDialog( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/error.nut`

<a id="InitEstablishUserPanel"></a>
### InitEstablishUserPanel

```
void InitEstablishUserPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_establishuser.nut`

<a id="InitEULADialog"></a>
### InitEULADialog

```
void InitEULADialog( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_eula_dialog.nut`

<a id="InitEventPackDisclosureDialogContentPanel"></a>
### InitEventPackDisclosureDialogContentPanel

```
void InitEventPackDisclosureDialogContentPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/confirm_purchase.nut`

<a id="InitEventShopTierDialog"></a>
### InitEventShopTierDialog

```
void InitEventShopTierDialog( var newMenuArg )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/event_shop_tier_dialog.nut`

<a id="InitEventThematicPackDisclosureDialogContentPanel"></a>
### InitEventThematicPackDisclosureDialogContentPanel

```
void InitEventThematicPackDisclosureDialogContentPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/confirm_purchase.nut`

<a id="InitFeatureTutorialDialog"></a>
### InitFeatureTutorialDialog

```
void InitFeatureTutorialDialog( var newMenuArg )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/feature_tutorial.nut`

<a id="InitFindFriendDialog"></a>
### InitFindFriendDialog

```
void InitFindFriendDialog( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/find_friend.nut`

<a id="InitFiringRangeSettingsGeneralPanel"></a>
### InitFiringRangeSettingsGeneralPanel

```
void InitFiringRangeSettingsGeneralPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_firing_range_settings_general.nut`

<a id="InitFiringRangeSettingsPanel"></a>
### InitFiringRangeSettingsPanel

```
void InitFiringRangeSettingsPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_firing_range_settings.nut`

<a id="InitFirstPersonReticleOptionsColorPanel"></a>
### InitFirstPersonReticleOptionsColorPanel

```
void InitFirstPersonReticleOptionsColorPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_firstperson_reticle_options_color.nut`

<a id="InitFirstPersonReticleOptionsMenu"></a>
### InitFirstPersonReticleOptionsMenu

```
void InitFirstPersonReticleOptionsMenu( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_firstperson_reticle_options.nut`

<a id="InitFooterOptions"></a>
### InitFooterOptions

```
void InitFooterOptions(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_footer.nut`

<a id="InitFriendRequestsPanel"></a>
### InitFriendRequestsPanel

```
void InitFriendRequestsPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_social.nut`

<a id="InitFriendsOtherPanel"></a>
### InitFriendsOtherPanel

```
void InitFriendsOtherPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_social.nut`

<a id="InitFriendsPanel"></a>
### InitFriendsPanel

```
void InitFriendsPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_social.nut`

<a id="InitFsLocalMatchMenu"></a>
### InitFsLocalMatchMenu

```
void InitFsLocalMatchMenu( var newMenuArg )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_fs_localmatch.nut`

<a id="InitFsModeSelectMenu"></a>
### InitFsModeSelectMenu

```
void InitFsModeSelectMenu( var newMenuArg )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_fs_modeselect.nut`

<a id="InitFsNewsMenu"></a>
### InitFsNewsMenu

```
void InitFsNewsMenu( var newMenuArg )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_fs_news.nut`

<a id="InitFSScenariosStandingsMenu"></a>
### InitFSScenariosStandingsMenu

```
void InitFSScenariosStandingsMenu( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/fs_scenarios/scenarios_ui.nut`

<a id="InitGamemodeSelectDialog"></a>
### InitGamemodeSelectDialog

```
void InitGamemodeSelectDialog( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/gamemode_select.nut`

<a id="InitGameModeSelectPrivatePanel"></a>
### InitGameModeSelectPrivatePanel

```
void InitGameModeSelectPrivatePanel( var newPanelArg )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/panel_gamemode_select_private.nut`

<a id="InitGameModeSelectPublicPanel"></a>
### InitGameModeSelectPublicPanel

```
void InitGameModeSelectPublicPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/panel_gamemode_select_public.nut`

<a id="InitGamemodesPanel"></a>
### InitGamemodesPanel

```
void InitGamemodesPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_gamemodes.nut`

<a id="InitGamepadConfigs"></a>
### InitGamepadConfigs

```
void InitGamepadConfigs(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="InitGamepadLayoutMenu"></a>
### InitGamepadLayoutMenu

```
void InitGamepadLayoutMenu( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_gamepad_layout.nut`

<a id="InitGammaMenu"></a>
### InitGammaMenu

```
void InitGammaMenu( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_gamma.nut`

<a id="InitGiftInformationDialog"></a>
### InitGiftInformationDialog

```
void InitGiftInformationDialog( var newMenuArg )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/gift_information_dialog.nut`

<a id="InitGiftingDialog"></a>
### InitGiftingDialog

```
void InitGiftingDialog( var newMenuArg )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/gift_friend_dialog.nut`

<a id="InitHudOptionsPanel"></a>
### InitHudOptionsPanel

```
void InitHudOptionsPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_hud_options.nut`

<a id="InitializeMinimapCoords"></a>
### InitializeMinimapCoords

```
void InitializeMinimapCoords( var minimapCoords, bool isLobby )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/clui_minimap_coords.nut`

<a id="InitInboxPanel"></a>
### InitInboxPanel

```
void InitInboxPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/promoUM.nut`

<a id="InitInspectMenu"></a>
### InitInspectMenu

```
void InitInspectMenu( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_social.nut`

<a id="InitIntroQuipsPanel"></a>
### InitIntroQuipsPanel

```
void InitIntroQuipsPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_quip_intro.nut`

<a id="InitInventoryFooter"></a>
### InitInventoryFooter

```
void InitInventoryFooter( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_survival_quick_inventory_v2.nut`

<a id="InitKillQuipsPanel"></a>
### InitKillQuipsPanel

```
void InitKillQuipsPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_quip_kill.nut`

<a id="InitLabArmoryPanel"></a>
### InitLabArmoryPanel

```
void InitLabArmoryPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_lab_armory.nut`

<a id="InitLabChallengesPanel"></a>
### InitLabChallengesPanel

```
void InitLabChallengesPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_lab_challenges.nut`

<a id="InitLabCollectionPanel"></a>
### InitLabCollectionPanel

```
void InitLabCollectionPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_lab_collection.nut`

<a id="InitLabPanel"></a>
### InitLabPanel

```
void InitLabPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_lab.nut`

<a id="InitLabPlayerPanel"></a>
### InitLabPlayerPanel

```
void InitLabPlayerPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_lab_player.nut`

<a id="InitLabRecorderPanel"></a>
### InitLabRecorderPanel

```
void InitLabRecorderPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_lab_recorder.nut`

<a id="InitLabTargetsPanel"></a>
### InitLabTargetsPanel

```
void InitLabTargetsPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_lab_targets.nut`

<a id="InitLangAoCDialog"></a>
### InitLangAoCDialog

```
void InitLangAoCDialog( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_lang_aoc_warn.nut`

<a id="InitLaserSightOptionsColorPanel"></a>
### InitLaserSightOptionsColorPanel

```
void InitLaserSightOptionsColorPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_laser_sight_options_color.nut`

<a id="InitLaserSightOptionsMenu"></a>
### InitLaserSightOptionsMenu

```
void InitLaserSightOptionsMenu( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_laser_sight_options.nut`

<a id="InitLegendPanelInventory"></a>
### InitLegendPanelInventory

```
void InitLegendPanelInventory( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_survival_quick_inventory_v2.nut`

<a id="InitLegendpassPanel"></a>
### InitLegendpassPanel

```
void InitLegendpassPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="InitLoadscreenPanel"></a>
### InitLoadscreenPanel

```
void InitLoadscreenPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_loadscreens.nut`

<a id="InitLoadscreenPreviewMenu"></a>
### InitLoadscreenPreviewMenu

```
void InitLoadscreenPreviewMenu( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_loadscreen_preview.nut`

<a id="InitLobbyMenu"></a>
### InitLobbyMenu

```
void InitLobbyMenu( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_lobby.nut`

<a id="InitLootPanel"></a>
### InitLootPanel

```
void InitLootPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_store.nut`

<a id="InitLoreReaderMenu"></a>
### InitLoreReaderMenu

```
void InitLoreReaderMenu( var newMenuArg )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_lore_reader.nut`

<a id="InitMainMenu"></a>
### InitMainMenu

```
void InitMainMenu( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_main.nut`

<a id="InitMainMenuPanel"></a>
### InitMainMenuPanel

```
void InitMainMenuPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_mainmenu.nut`

<a id="InitMainMenuServerBrowserPanel"></a>
### InitMainMenuServerBrowserPanel

```
void InitMainMenuServerBrowserPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_serverbrowser.nut`

<a id="InitMapEditorModelMenu"></a>
### InitMapEditorModelMenu

```
void InitMapEditorModelMenu( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_mapeditor_models.nut`

<a id="InitMatchLeaderboard"></a>
### InitMatchLeaderboard

```
void InitMatchLeaderboard( var newMenuArg )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/FlowstateLeaderboard/leaderboard.nut`

<a id="InitMatchmakingOverlay"></a>
### InitMatchmakingOverlay

```
void InitMatchmakingOverlay(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_matchmaking_overlay.nut`

<a id="InitMenus"></a>
### InitMenus

```
void InitMenus(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="InitMiniPromo"></a>
### InitMiniPromo

```
void InitMiniPromo( var button, var newsButton, var newsButtonIcon, var viewPacksButton )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/mini_promo.nut`

<a id="InitMiscCustomizeMenu"></a>
### InitMiscCustomizeMenu

```
void InitMiscCustomizeMenu( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_misc_customize.nut`

<a id="InitMiscMenu"></a>
### InitMiscMenu

```
void InitMiscMenu( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_misc.nut`

<a id="InitModeSelectDialog"></a>
### InitModeSelectDialog

```
void InitModeSelectDialog( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/mode_select.nut`

<a id="InitModeSelectPopUp"></a>
### InitModeSelectPopUp

```
void InitModeSelectPopUp( var newMenuArg )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_social.nut`

<a id="InitModSettingsPanel"></a>
### InitModSettingsPanel

```
void InitModSettingsPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_mod_settings.nut`

<a id="InitModsPanel"></a>
### InitModsPanel

```
void InitModsPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_mods.nut`
- Setup

<a id="InitMultiPackDisclosureHeaderPanel"></a>
### InitMultiPackDisclosureHeaderPanel

```
void InitMultiPackDisclosureHeaderPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/confirm_purchase.nut`

<a id="InitMusicPackPanel"></a>
### InitMusicPackPanel

```
void InitMusicPackPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_music_pack.nut`

<a id="InitNewplayerpassPanel"></a>
### InitNewplayerpassPanel

```
void InitNewplayerpassPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="InitNotificationsMenu"></a>
### InitNotificationsMenu

```
void InitNotificationsMenu( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/notifications.nut`

<a id="InitOKDialog"></a>
### InitOKDialog

```
void InitOKDialog( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/confirm_dialog.nut`

<a id="InitPackInfoDialog"></a>
### InitPackInfoDialog

```
void InitPackInfoDialog( var newMenuArg )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/pack_information_dialog.nut`

<a id="InitPassPurchaseMenu"></a>
### InitPassPurchaseMenu

```
void InitPassPurchaseMenu( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="InitPlayerTagDialog"></a>
### InitPlayerTagDialog

```
void InitPlayerTagDialog( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_player_tag_dialog.nut`

<a id="InitPlayPanel"></a>
### InitPlayPanel

```
void InitPlayPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="InitPlayVideoMenu"></a>
### InitPlayVideoMenu

```
void InitPlayVideoMenu( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_play_video.nut`

<a id="InitPostGameArenasRankedMenu"></a>
### InitPostGameArenasRankedMenu

```
void InitPostGameArenasRankedMenu( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_post_game_arenas_ranked.nut`

<a id="InitPostGameBattlePassMenu"></a>
### InitPostGameBattlePassMenu

```
void InitPostGameBattlePassMenu( var newMenuArg )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_post_game_battlepass.nut`

<a id="InitPostGameCupsMenu"></a>
### InitPostGameCupsMenu

```
void InitPostGameCupsMenu( var newMenuArg )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_post_game_cups.nut`

<a id="InitPostGameCupsPanel"></a>
### InitPostGameCupsPanel

```
void InitPostGameCupsPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_post_game_cups.nut`

<a id="InitPostGameGeneralPanel"></a>
### InitPostGameGeneralPanel

```
void InitPostGameGeneralPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_postgame_general.nut`

<a id="InitPostGameMenu"></a>
### InitPostGameMenu

```
void InitPostGameMenu( var newMenuArg )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_postgame.nut`

<a id="InitPostGameRankedMenu"></a>
### InitPostGameRankedMenu

```
void InitPostGameRankedMenu( var newMenuArg )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_post_game_ranked.nut`

<a id="InitPostGameRankedSummaryPanel"></a>
### InitPostGameRankedSummaryPanel

```
void InitPostGameRankedSummaryPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_post_game_ranked.nut`

<a id="InitPostGameWeaponTrialCelebrationsMenu"></a>
### InitPostGameWeaponTrialCelebrationsMenu

```
void InitPostGameWeaponTrialCelebrationsMenu( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_postgame_weapon_trial_celebrations.nut`

<a id="InitPrivateMatchAdminPanel"></a>
### InitPrivateMatchAdminPanel

```
void InitPrivateMatchAdminPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_gamestatus_private_match.nut`

<a id="InitPrivateMatchGamemodeSelectDialog"></a>
### InitPrivateMatchGamemodeSelectDialog

```
void InitPrivateMatchGamemodeSelectDialog( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/gamemode_select_private_match.nut`

<a id="InitPrivateMatchGameStatusMenu"></a>
### InitPrivateMatchGameStatusMenu

```
void InitPrivateMatchGameStatusMenu( var menu )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/menu_gamestatus_private_match.nut`

<a id="InitPrivateMatchMapSelect"></a>
### InitPrivateMatchMapSelect

```
void InitPrivateMatchMapSelect( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/private_match_map_select.nut`

<a id="InitPrivateMatchOverviewPanel"></a>
### InitPrivateMatchOverviewPanel

```
void InitPrivateMatchOverviewPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_gamestatus_private_match.nut`

<a id="InitPrivateMatchSpectCharSelectMenu"></a>
### InitPrivateMatchSpectCharSelectMenu

```
void InitPrivateMatchSpectCharSelectMenu( var newMenuArg )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/menu_private_match_spec_char_select.nut`

<a id="InitPrivateMatchSummaryPanel"></a>
### InitPrivateMatchSummaryPanel

```
void InitPrivateMatchSummaryPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_gamestatus_private_match.nut`

<a id="InitProcessingDialog"></a>
### InitProcessingDialog

```
void InitProcessingDialog( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_sound.nut`

<a id="InitProgressionTray"></a>
### InitProgressionTray

```
void InitProgressionTray( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/progression_tray.nut`

<a id="InitPromoData"></a>
### InitPromoData

```
void InitPromoData(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_promo_data.nut`

<a id="InitPromoDialogUM"></a>
### InitPromoDialogUM

```
void InitPromoDialogUM( var newMenuArg )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/promoUM.nut`

<a id="InitPromoPanel"></a>
### InitPromoPanel

```
void InitPromoPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/promoUM.nut`

<a id="InitQuickSwapMenu"></a>
### InitQuickSwapMenu

```
void InitQuickSwapMenu( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_survival_quick_swap.nut`

<a id="InitQuipsPanel"></a>
### InitQuipsPanel

```
void InitQuipsPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_equippable_quips_v2.nut`

<a id="InitRankedInfoMenu"></a>
### InitRankedInfoMenu

```
void InitRankedInfoMenu( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_ranked_info.nut`

<a id="InitRankedScoreBarRuiForDoubleBadge"></a>
### InitRankedScoreBarRuiForDoubleBadge

```
void InitRankedScoreBarRuiForDoubleBadge( var rui, int score, int ladderPosition )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_post_game_ranked.nut`

<a id="InitReplaysMenu"></a>
### InitReplaysMenu

```
void InitReplaysMenu( var newMenuArg )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_replays.nut`

<a id="InitReportPlayerDialog"></a>
### InitReportPlayerDialog

```
void InitReportPlayerDialog( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/report_player.nut`

<a id="InitReportReasonPopup"></a>
### InitReportReasonPopup

```
void InitReportReasonPopup( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/report_player.nut`

<a id="InitRequeueDialog"></a>
### InitRequeueDialog

```
void InitRequeueDialog( var newMenuArg )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/requeue.nut`

<a id="InitRespawnOverlay"></a>
### InitRespawnOverlay

```
void InitRespawnOverlay(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_respawn_overlay.nut`

<a id="InitReturningplayerpassPanel"></a>
### InitReturningplayerpassPanel

```
void InitReturningplayerpassPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="InitRewardCeremonyMenu"></a>
### InitRewardCeremonyMenu

```
void InitRewardCeremonyMenu( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_reward_ceremony.nut`

<a id="InitRewardPurchaseDialog"></a>
### InitRewardPurchaseDialog

```
void InitRewardPurchaseDialog( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/reward_purchase_dialog.nut`

<a id="InitRTKInspectMenu"></a>
### InitRTKInspectMenu

```
void InitRTKInspectMenu( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_social.nut`

<a id="InitRTKRewardCeremonyAnimationMenu"></a>
### InitRTKRewardCeremonyAnimationMenu

```
void InitRTKRewardCeremonyAnimationMenu( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/rtk_reward_ceremony_animation_controller.nut`

<a id="InitScoreboardTransition"></a>
### InitScoreboardTransition

```
void InitScoreboardTransition( var newMenuArg )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_scoreboard_transition.nut`

<a id="InitSeasonPanel"></a>
### InitSeasonPanel

```
void InitSeasonPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_season.nut`

<a id="InitSeasonSelectPopUp"></a>
### InitSeasonSelectPopUp

```
void InitSeasonSelectPopUp( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_social.nut`

<a id="InitSelectSlotDefaultPanel"></a>
### InitSelectSlotDefaultPanel

```
void InitSelectSlotDefaultPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/panel_select_slot_default.nut`

<a id="InitSelectSlotDialog"></a>
### InitSelectSlotDialog

```
void InitSelectSlotDialog( var newMenuArg )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/select_slot.nut`

<a id="InitSelectSlotEmotesPanel"></a>
### InitSelectSlotEmotesPanel

```
void InitSelectSlotEmotesPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/panel_select_slot_quips.nut`

<a id="InitServerBrowserMenu"></a>
### InitServerBrowserMenu

```
void InitServerBrowserMenu( var newMenuArg )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_serverbrowser.nut`

<a id="InitServerBrowserPanel"></a>
### InitServerBrowserPanel

```
void InitServerBrowserPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_serverbrowser.nut`

<a id="InitSetTeamNameDialogMenu"></a>
### InitSetTeamNameDialogMenu

```
void InitSetTeamNameDialogMenu( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_postgame_private_match.nut`

<a id="InitSettingsPanel"></a>
### InitSettingsPanel

```
void InitSettingsPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_settings.nut`

<a id="InitSkydiveEmotesPanel"></a>
### InitSkydiveEmotesPanel

```
void InitSkydiveEmotesPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_skydive_emotes.nut`

<a id="InitSkydiveTrailPanel"></a>
### InitSkydiveTrailPanel

```
void InitSkydiveTrailPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_skydive_trail.nut`

<a id="InitSocialEventPopup"></a>
### InitSocialEventPopup

```
void InitSocialEventPopup( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/social_event_popup.nut`

<a id="InitSocialMenu"></a>
### InitSocialMenu

```
void InitSocialMenu( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_social.nut`

<a id="InitSoundPanel"></a>
### InitSoundPanel

```
void InitSoundPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_sound.nut`

<a id="InitSquadFooter"></a>
### InitSquadFooter

```
void InitSquadFooter( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_survival_quick_inventory_v2.nut`

<a id="InitSquadPanel"></a>
### InitSquadPanel

```
void InitSquadPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_squad.nut`

<a id="InitStatsPerformancePanel"></a>
### InitStatsPerformancePanel

```
void InitStatsPerformancePanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_stats_performance.nut`

<a id="InitStatsSummaryPanel"></a>
### InitStatsSummaryPanel

```
void InitStatsSummaryPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_stats_summary.nut`

<a id="InitStoreInspectMenu"></a>
### InitStoreInspectMenu

```
void InitStoreInspectMenu( var newMenuArg )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_store_inspect.nut`

<a id="InitStoreMythicInspectMenu"></a>
### InitStoreMythicInspectMenu

```
void InitStoreMythicInspectMenu( var newMenuArg )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_store_mythic_inspect.nut`

<a id="InitStoreOfferSetItemsMenu"></a>
### InitStoreOfferSetItemsMenu

```
void InitStoreOfferSetItemsMenu( var newMenuArg )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_store_offer_set_items.nut`

<a id="InitStoreOfferSetItemsPanel"></a>
### InitStoreOfferSetItemsPanel

```
void InitStoreOfferSetItemsPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_store_offer_set_items.nut`

<a id="InitStoreOnlyMilestoneEventsMenu"></a>
### InitStoreOnlyMilestoneEventsMenu

```
void InitStoreOnlyMilestoneEventsMenu( var newMenuArg )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_store_milestone_events.nut`

<a id="InitStoreOnlyMilestoneEventsPanel"></a>
### InitStoreOnlyMilestoneEventsPanel

```
void InitStoreOnlyMilestoneEventsPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_store_milestone_events.nut`

<a id="InitStorePanel"></a>
### InitStorePanel

```
void InitStorePanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_store.nut`

<a id="InitStoryEventAboutDialog"></a>
### InitStoryEventAboutDialog

```
void InitStoryEventAboutDialog( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/story_event_about.nut`

<a id="InitSurveys"></a>
### InitSurveys

```
void InitSurveys(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_surveys.nut`

<a id="InitSurvivalGroundList"></a>
### InitSurvivalGroundList

```
void InitSurvivalGroundList( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/survival_ground_list.nut`

<a id="InitSurvivalInventoryAboutPanel"></a>
### InitSurvivalInventoryAboutPanel

```
void InitSurvivalInventoryAboutPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_survival_inventory_about.nut`

<a id="InitSurvivalInventoryMenu"></a>
### InitSurvivalInventoryMenu

```
void InitSurvivalInventoryMenu( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_survival_inventory.nut`

<a id="InitSurvivalQuickInventoryPanel"></a>
### InitSurvivalQuickInventoryPanel

```
void InitSurvivalQuickInventoryPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_survival_quick_inventory_v2.nut`

<a id="InitSweepstakesFlowDialog"></a>
### InitSweepstakesFlowDialog

```
void InitSweepstakesFlowDialog( var newMenuArg )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/event_shop_sweepstakes_flow_dialog.nut`

<a id="InitSweepstakesRulesDialog"></a>
### InitSweepstakesRulesDialog

```
void InitSweepstakesRulesDialog( var newMenuArg )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/event_shop_sweepstakes_rules_dialog.nut`

<a id="InitSystemMenu"></a>
### InitSystemMenu

```
void InitSystemMenu( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_system.nut`

<a id="InitTabs"></a>
### InitTabs

```
void InitTabs(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="InitTeamsScoreboardPanel"></a>
### InitTeamsScoreboardPanel

```
void InitTeamsScoreboardPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_teams_scoreboard.nut`

<a id="InitTestMenu"></a>
### InitTestMenu

```
void InitTestMenu(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_test.nut`

<a id="InitTextEntryDialog"></a>
### InitTextEntryDialog

```
void InitTextEntryDialog( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/confirm_dialog.nut`

<a id="InitThematicPackDisclosureDialogContentPanel0"></a>
### InitThematicPackDisclosureDialogContentPanel0

```
void InitThematicPackDisclosureDialogContentPanel0( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/confirm_purchase.nut`

<a id="InitThematicPackDisclosureDialogContentPanel1"></a>
### InitThematicPackDisclosureDialogContentPanel1

```
void InitThematicPackDisclosureDialogContentPanel1( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/confirm_purchase.nut`

<a id="InitThematicPackDisclosureDialogContentPanel2"></a>
### InitThematicPackDisclosureDialogContentPanel2

```
void InitThematicPackDisclosureDialogContentPanel2( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/confirm_purchase.nut`

<a id="InitThematicPackDisclosureDialogContentPanel3"></a>
### InitThematicPackDisclosureDialogContentPanel3

```
void InitThematicPackDisclosureDialogContentPanel3( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/confirm_purchase.nut`

<a id="InitTwoFactorInformationDialog"></a>
### InitTwoFactorInformationDialog

```
void InitTwoFactorInformationDialog( var newMenuArg )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/gift_information_dialog.nut`

<a id="InitUniversalMeleeInspectMenu"></a>
### InitUniversalMeleeInspectMenu

```
void InitUniversalMeleeInspectMenu( var newMenuArg )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_universal_melee_inspect.nut`

<a id="InitVideoPanel"></a>
### InitVideoPanel

```
void InitVideoPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_video.nut`

<a id="InitVideoPanelForCode"></a>
### InitVideoPanelForCode

```
void InitVideoPanelForCode( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_video.nut`

<a id="InitWeaponCharmsPanel"></a>
### InitWeaponCharmsPanel

```
void InitWeaponCharmsPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_weapon_charms.nut`

<a id="InitWeaponSkinsPanel"></a>
### InitWeaponSkinsPanel

```
void InitWeaponSkinsPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_weapon_skins.nut`

<a id="InitXPEarnedDisplay"></a>
### InitXPEarnedDisplay

```
int InitXPEarnedDisplay( var xpEarnedRui, array<int> xpTypes, string headerText, string subHeaderText, bool isBattlePass, vector sectionColor )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_postgame_general.nut`

<a id="InputDef"></a>
### InputDef

```
struct InputDef
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/ui_vscript.gnut`

```
int input
int alignment = LEFT
bool clickable = false
string gamepadLabel
var vguiElem
string mouseLabel
bool functionref() conditionCheckFunc
bool lastConditionCheckResult
void functionref( var ) activateFunc
void functionref( InputDef ) updateFunc
bool routeNavigationEdge = false
string routeDestinationUrl = ""
string routeSourceUrl = ""
string routeActionName = ""
string routeActionKind = " "
```

<a id="InspectFriend"></a>
### InspectFriend

```
void InspectFriend( Friend friend, bool attemptRTKMenu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_social.nut`

<a id="InspectFriendForceEADP"></a>
### InspectFriendForceEADP

```
void InspectFriendForceEADP( Friend friend, bool forceEADP )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_social.nut`

<a id="INVALID_TAB_INDEX"></a>
### INVALID_TAB_INDEX

```
const int INVALID_TAB_INDEX = -1
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/_tabs.nut`

<a id="InviteFriends"></a>
### InviteFriends

```
void InviteFriends(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="InviteFriendsButton_OnActivate"></a>
### InviteFriendsButton_OnActivate

```
void InviteFriendsButton_OnActivate( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="IsBattlepassFromTagIcon"></a>
### IsBattlepassFromTagIcon

```
bool IsBattlepassFromTagIcon( string tagIcon )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/legend_locker_ala_carte.gnut`

<a id="IsBattlepassMilestoneEnabled"></a>
### IsBattlepassMilestoneEnabled

```
bool IsBattlepassMilestoneEnabled(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_battlepass_milestone.nut`

<a id="IsBattlepassMilestoneMenuOpened"></a>
### IsBattlepassMilestoneMenuOpened

```
bool IsBattlepassMilestoneMenuOpened(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_battlepass_milestone.nut`

<a id="IsCommsMenuOpen"></a>
### IsCommsMenuOpen

```
bool IsCommsMenuOpen(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="IsConnectingToMatch"></a>
### IsConnectingToMatch

```
bool IsConnectingToMatch(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_matchmaking_overlay.nut`

<a id="IsCrossProgressing"></a>
### IsCrossProgressing

```
bool IsCrossProgressing(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_mainmenu.nut`

<a id="IsDialog"></a>
### IsDialog

```
bool IsDialog( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="IsDialogOnlyActiveMenu"></a>
### IsDialogOnlyActiveMenu

```
bool IsDialogOnlyActiveMenu(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="IsElementFullyInside"></a>
### IsElementFullyInside

```
bool IsElementFullyInside( var element, UIPos pos, UISize size )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_utility.gnut`

<a id="IsElementInside"></a>
### IsElementInside

```
bool IsElementInside( var element, UIPos pos, UISize size )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_utility.gnut`

<a id="IsEULAAccepted"></a>
### IsEULAAccepted

```
bool IsEULAAccepted(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_eula_dialog.nut`

<a id="IsEventFromTagIcon"></a>
### IsEventFromTagIcon

```
bool IsEventFromTagIcon( string tagIcon )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/legend_locker_ala_carte.gnut`

<a id="IsGamepadCursorEnabled"></a>
### IsGamepadCursorEnabled

```
bool IsGamepadCursorEnabled( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="IsGroundListMenuOpen"></a>
### IsGroundListMenuOpen

```
bool IsGroundListMenuOpen(  )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/survival_ground_list.nut`

<a id="IsImagePakLoading"></a>
### IsImagePakLoading

```
bool IsImagePakLoading( string rpakName )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/image_pak_load.nut`

<a id="IsLoadScreenFinished"></a>
### IsLoadScreenFinished

```
bool IsLoadScreenFinished(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="IsLobbyAndEULAAccepted"></a>
### IsLobbyAndEULAAccepted

```
bool IsLobbyAndEULAAccepted(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_eula_dialog.nut`

<a id="IsLocalPlayerExemptFromNewPlayerOrientation"></a>
### IsLocalPlayerExemptFromNewPlayerOrientation

```
bool IsLocalPlayerExemptFromNewPlayerOrientation(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_lobby_playlist_utility.nut`

<a id="IsLocalPlayerExemptFromTraining"></a>
### IsLocalPlayerExemptFromTraining

```
bool IsLocalPlayerExemptFromTraining(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="IsMatchPreferenceFlagActive"></a>
### IsMatchPreferenceFlagActive

```
bool IsMatchPreferenceFlagActive( int matchPrefFlag )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_social.nut`

<a id="IsMenuVisible"></a>
### IsMenuVisible

```
bool IsMenuVisible( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="IsModeSelectMenuOpen"></a>
### IsModeSelectMenuOpen

```
bool IsModeSelectMenuOpen(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="IsOptInEnabled"></a>
### IsOptInEnabled

```
bool IsOptInEnabled(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_system.nut`

<a id="IsPanelActive"></a>
### IsPanelActive

```
bool IsPanelActive( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="IsPanelTabbed"></a>
### IsPanelTabbed

```
bool IsPanelTabbed( var parentPanel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="IsPlayerAlone"></a>
### IsPlayerAlone

```
bool IsPlayerAlone(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_utility.gnut`

<a id="IsPlayerEADPFriend"></a>
### IsPlayerEADPFriend

```
bool IsPlayerEADPFriend(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_social.nut`

<a id="IsPlaylistAllowedDuringNewPlayerExperimentation"></a>
### IsPlaylistAllowedDuringNewPlayerExperimentation

```
bool IsPlaylistAllowedDuringNewPlayerExperimentation( string playlist )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_lobby_playlist_utility.nut`

<a id="IsPlaylistLockedForEvent"></a>
### IsPlaylistLockedForEvent

```
bool IsPlaylistLockedForEvent( string playlistName )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_lobby_playlist_utility.nut`

<a id="IsPlayPanelCurrentlyTopLevel"></a>
### IsPlayPanelCurrentlyTopLevel

```
bool IsPlayPanelCurrentlyTopLevel(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="IsPlayVideoMenuPlayingVideo"></a>
### IsPlayVideoMenuPlayingVideo

```
bool IsPlayVideoMenuPlayingVideo(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_play_video.nut`

<a id="IsPopup"></a>
### IsPopup

```
bool IsPopup( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="IsPostGameMenuValid"></a>
### IsPostGameMenuValid

```
bool IsPostGameMenuValid( bool checkTime = false )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_postgame.nut`

<a id="IsPreloadingMap"></a>
### IsPreloadingMap

```
bool IsPreloadingMap(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_utility.gnut`

<a id="IsPrivateMatchGameStatusMenuOpen"></a>
### IsPrivateMatchGameStatusMenuOpen

```
bool IsPrivateMatchGameStatusMenuOpen(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_gamestatus_private_match.nut`

<a id="IsPrivateMatchPostGameMenuValid"></a>
### IsPrivateMatchPostGameMenuValid

```
bool IsPrivateMatchPostGameMenuValid( bool checkTime = false )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_postgame_private_match.nut`

<a id="IsPrivateMatchSpectCharSelectMenuOpen"></a>
### IsPrivateMatchSpectCharSelectMenuOpen

```
bool IsPrivateMatchSpectCharSelectMenuOpen(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_private_match_spec_char_select.nut`

<a id="IsProgressionTrayEnabled"></a>
### IsProgressionTrayEnabled

```
bool IsProgressionTrayEnabled(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/progression_tray.nut`

<a id="IsProgressionTrayOpen"></a>
### IsProgressionTrayOpen

```
bool IsProgressionTrayOpen(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/progression_tray.nut`

<a id="IsSeaonPanelCurrentlyTopLevel"></a>
### IsSeaonPanelCurrentlyTopLevel

```
bool IsSeaonPanelCurrentlyTopLevel(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_season.nut`

<a id="IsSearchingForPartyServer"></a>
### IsSearchingForPartyServer

```
bool IsSearchingForPartyServer(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_mainmenu.nut`

<a id="IsSelfClosingMenu"></a>
### IsSelfClosingMenu

```
bool IsSelfClosingMenu( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="IsSendOpenInviteTrue"></a>
### IsSendOpenInviteTrue

```
bool IsSendOpenInviteTrue(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_matchmaking_utility.nut`

<a id="IsShowingMap"></a>
### IsShowingMap

```
bool IsShowingMap(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="IsSocialPopupActive"></a>
### IsSocialPopupActive

```
bool IsSocialPopupActive(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/social_event_popup.nut`

<a id="IsSurvivalInventoryMenuOpen"></a>
### IsSurvivalInventoryMenuOpen

```
bool IsSurvivalInventoryMenuOpen(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_survival_inventory.nut`

<a id="IsSurvivalMenuEnabled"></a>
### IsSurvivalMenuEnabled

```
bool IsSurvivalMenuEnabled(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_survival_inventory.nut`

<a id="IsTabActive"></a>
### IsTabActive

```
bool IsTabActive( TabData tabData )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="IsTabIndexEnabled"></a>
### IsTabIndexEnabled

```
bool IsTabIndexEnabled( TabData tabData, int tabIndex )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="IsTabIndexVisible"></a>
### IsTabIndexVisible

```
bool IsTabIndexVisible( TabData tabData, int tabIndex )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="IsTabPanelActive"></a>
### IsTabPanelActive

```
bool IsTabPanelActive( var tabPanel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="IsTenThousandOrMore"></a>
### IsTenThousandOrMore

```
bool IsTenThousandOrMore( var value )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/clui_menus.nut`

<a id="IsTopLevelCustomizeContextValid"></a>
### IsTopLevelCustomizeContextValid

```
bool IsTopLevelCustomizeContextValid(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="IsUserAwaitingForConfirmation"></a>
### IsUserAwaitingForConfirmation

```
bool IsUserAwaitingForConfirmation(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/confirm_purchase.nut`

<a id="IsUserHudOptionsDisplayed"></a>
### IsUserHudOptionsDisplayed

```
bool IsUserHudOptionsDisplayed(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_hud_options.nut`

<a id="IsValidUMAction"></a>
### IsValidUMAction

```
bool IsValidUMAction( UMAction action, string uiLocation )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_promo_data.nut`

<a id="IsWalletModalOpened"></a>
### IsWalletModalOpened

```
bool IsWalletModalOpened(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_store.nut`

<a id="JoinMatchAsPartySpectatorDialog"></a>
### JoinMatchAsPartySpectatorDialog

```
void JoinMatchAsPartySpectatorDialog( bool wasWaitlisted )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_social.nut`

<a id="JoinMatchAsPartySpectatorFailedAddedToWaitlistDialog"></a>
### JoinMatchAsPartySpectatorFailedAddedToWaitlistDialog

```
void JoinMatchAsPartySpectatorFailedAddedToWaitlistDialog(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="JoinMatchAsWaitlistedPartySpectatorDialog"></a>
### JoinMatchAsWaitlistedPartySpectatorDialog

```
void JoinMatchAsWaitlistedPartySpectatorDialog(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="JumpToBPPresaleStoreOffer"></a>
### JumpToBPPresaleStoreOffer

```
void JumpToBPPresaleStoreOffer( GRXScriptOffer offer, TabDef tabDef )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_store.nut`

<a id="JumpToCharacterCustomize"></a>
### JumpToCharacterCustomize

```
void JumpToCharacterCustomize( ItemFlavor character )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_characters.nut`

<a id="JumpToCharactersTab"></a>
### JumpToCharactersTab

```
void JumpToCharactersTab(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_characters.nut`

<a id="JumpToHeirloomShop"></a>
### JumpToHeirloomShop

```
void JumpToHeirloomShop(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_store.nut`

<a id="JumpToMythicSection"></a>
### JumpToMythicSection

```
void JumpToMythicSection( string sectionName )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_store.nut`

<a id="JumpToSeasonTab"></a>
### JumpToSeasonTab

```
void JumpToSeasonTab( string activateSubPanel = "" )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_season.nut`

<a id="JumpToSpecialOffersSection"></a>
### JumpToSpecialOffersSection

```
void JumpToSpecialOffersSection( string sectionName )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_store.nut`

<a id="JumpToStoreMilestoneEventsMenu"></a>
### JumpToStoreMilestoneEventsMenu

```
void JumpToStoreMilestoneEventsMenu( string eventToFocus = "", string fromPageId = "", bool isDeeplink = false )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_store_milestone_events.nut`

<a id="JumpToStoreOffer"></a>
### JumpToStoreOffer

```
void JumpToStoreOffer( string panel, string storeOfferName )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_store.nut`

<a id="JumpToStorePacks"></a>
### JumpToStorePacks

```
void JumpToStorePacks(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_store.nut`

<a id="JumpToStorePanel"></a>
### JumpToStorePanel

```
bool JumpToStorePanel( string panelName )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_store.nut`

<a id="JumpToStoreSection"></a>
### JumpToStoreSection

```
void JumpToStoreSection( string sectionName )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_store.nut`

<a id="JumpToStoreTab"></a>
### JumpToStoreTab

```
void JumpToStoreTab(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_store.nut`

<a id="Lab_AddGateListener"></a>
### Lab_AddGateListener

```
void Lab_AddGateListener( void functionref() listener )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_lab.nut`

<a id="Lab_GetCheats"></a>
### Lab_GetCheats

```
bool Lab_GetCheats(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_lab.nut`

<a id="Lab_HasNew"></a>
### Lab_HasNew

```
bool Lab_HasNew(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_lab.nut`
- The LAB tab carries a dot until it has been opened once, and again whenever a sub-tab has something this player has not looked at.

<a id="Lab_IsHostSeat"></a>
### Lab_IsHostSeat

```
bool Lab_IsHostSeat(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_lab.nut`

<a id="Lab_RefreshNew"></a>
### Lab_RefreshNew

```
void Lab_RefreshNew(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_lab.nut`

<a id="Lab_RefreshState"></a>
### Lab_RefreshState

```
void Lab_RefreshState(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_lab.nut`
- Asks the client for sv_cheats and whether we hold the first player slot.

<a id="Lab_SetDetails"></a>
### Lab_SetDetails

```
void Lab_SetDetails( string title, string desc )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_lab.nut`

<a id="Lab_SetRowState"></a>
### Lab_SetRowState

```
void Lab_SetRowState( var button, bool hostOnly = false )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_lab.nut`
- A row is live only when cheats are on, and host-only rows also need the seat.

<a id="Lab_SetState"></a>
### Lab_SetState

```
void Lab_SetState( bool cheats, bool hostSeat )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_lab.nut`
- Client -> UI. Both gates arrive together so a sub-panel only rebuilds once.

<a id="Lab_SetupRow"></a>
### Lab_SetupRow

```
void Lab_SetupRow( var button, string name, string desc, bool hostOnly = false )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_lab.nut`
- Shared row wiring: label, tooltip and the details pane all come from one call. hostOnly drives the settings marker retail uses for leader-only rows.

<a id="Lab_StyleTab"></a>
### Lab_StyleTab

```
void Lab_StyleTab( TabDef tabdef )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_lab.nut`
- The yellow of our own top tabs.

<a id="Lab_TryOpenSystemMenu"></a>
### Lab_TryOpenSystemMenu

```
void Lab_TryOpenSystemMenu( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_lab.nut`

<a id="LabArmory_CatalogBegin"></a>
### LabArmory_CatalogBegin

```
void LabArmory_CatalogBegin( string categoryKey )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_lab_armory.nut`

<a id="LabArmory_CatalogEnd"></a>
### LabArmory_CatalogEnd

```
void LabArmory_CatalogEnd( string categoryKey )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_lab_armory.nut`

<a id="LabArmory_CatalogRow"></a>
### LabArmory_CatalogRow

```
void LabArmory_CatalogRow( string ref, string display, int tier )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_lab_armory.nut`

<a id="LabArmory_SelectCategory"></a>
### LabArmory_SelectCategory

```
void LabArmory_SelectCategory( string categoryKey )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_lab_armory.nut`

<a id="LabArmory_SetCategories"></a>
### LabArmory_SetCategories

```
void LabArmory_SetCategories( string keysCsv, string labelsCsv )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_lab_armory.nut`
- Client -> UI: the loot categories this build actually has, plus our weapons entry.

<a id="LabChallenges_SetState"></a>
### LabChallenges_SetState

```
void LabChallenges_SetState( int durationSec, int mode = -1 )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_lab_challenges.nut`
- Server -> UI through the Targets sync; durationSec <= 0 leaves the pick alone.

<a id="LABCL_ACT_H"></a>
### LABCL_ACT_H

```
const float LABCL_ACT_H = 56.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lab_coll_layout.nut`

<a id="LABCL_ACT_Y"></a>
### LABCL_ACT_Y

```
const float LABCL_ACT_Y = 904.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lab_coll_layout.nut`

<a id="LABCL_ASIDE_IW"></a>
### LABCL_ASIDE_IW

```
const float LABCL_ASIDE_IW = 508.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lab_coll_layout.nut`

<a id="LABCL_ASIDE_IX"></a>
### LABCL_ASIDE_IX

```
const float LABCL_ASIDE_IX = 1274.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lab_coll_layout.nut`

<a id="LABCL_BAR_H"></a>
### LABCL_BAR_H

```
const float LABCL_BAR_H = 26.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lab_coll_layout.nut`

<a id="LABCL_BAR_W"></a>
### LABCL_BAR_W

```
const float LABCL_BAR_W = 504.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lab_coll_layout.nut`

<a id="LABCL_BAR_X"></a>
### LABCL_BAR_X

```
const float LABCL_BAR_X = 1276.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lab_coll_layout.nut`

<a id="LABCL_CAT_ROWS"></a>
### LABCL_CAT_ROWS

```
const int LABCL_CAT_ROWS = 6
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lab_coll_layout.nut`

<a id="LABCL_HUE_Y"></a>
### LABCL_HUE_Y

```
const float LABCL_HUE_Y = 706.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lab_coll_layout.nut`

<a id="LABCL_OPT_ARROW"></a>
### LABCL_OPT_ARROW

```
const float LABCL_OPT_ARROW = 46.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lab_coll_layout.nut`

<a id="LABCL_OPT_H"></a>
### LABCL_OPT_H

```
const float LABCL_OPT_H = 46.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lab_coll_layout.nut`

<a id="LABCL_OPT_Y"></a>
### LABCL_OPT_Y

```
const float LABCL_OPT_Y = 812.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lab_coll_layout.nut`

<a id="LABCL_REMOVE_W"></a>
### LABCL_REMOVE_W

```
const float LABCL_REMOVE_W = 150.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lab_coll_layout.nut`

<a id="LABCL_SHADE_SEGS"></a>
### LABCL_SHADE_SEGS

```
const int LABCL_SHADE_SEGS = 36
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lab_coll_layout.nut`

<a id="LABCL_SHADE_Y"></a>
### LABCL_SHADE_Y

```
const float LABCL_SHADE_Y = 742.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lab_coll_layout.nut`

<a id="LABCL_SRC_ROWS"></a>
### LABCL_SRC_ROWS

```
const int LABCL_SRC_ROWS = 12
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lab_coll_layout.nut`

<a id="LABCL_STAGE_H"></a>
### LABCL_STAGE_H

```
const float LABCL_STAGE_H = 438.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lab_coll_layout.nut`

<a id="LABCL_STAGE_W"></a>
### LABCL_STAGE_W

```
const float LABCL_STAGE_W = 556.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lab_coll_layout.nut`

<a id="LABCL_STAGE_X"></a>
### LABCL_STAGE_X

```
const float LABCL_STAGE_X = 1250.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lab_coll_layout.nut`

<a id="LABCL_STAGE_Y"></a>
### LABCL_STAGE_Y

```
const float LABCL_STAGE_Y = 112.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lab_coll_layout.nut`

<a id="LABCL_TILE_COLS"></a>
### LABCL_TILE_COLS

```
const int LABCL_TILE_COLS = 3
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lab_coll_layout.nut`

<a id="LABCL_TILE_W"></a>
### LABCL_TILE_W

```
const float LABCL_TILE_W = 265.3333
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lab_coll_layout.nut`

<a id="LABCL_TILES"></a>
### LABCL_TILES

```
const int LABCL_TILES = 36
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lab_coll_layout.nut`

<a id="LABCL_WORN_SLOTS"></a>
### LABCL_WORN_SLOTS

```
const int LABCL_WORN_SLOTS = 2
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lab_coll_layout.nut`

<a id="LabCollection_HasNew"></a>
### LabCollection_HasNew

```
bool LabCollection_HasNew(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_lab_collection.nut`
- The tab carries a dot until it has been opened once, and while it lists something new.

<a id="LabCollection_OnHeirloomNotice"></a>
### LabCollection_OnHeirloomNotice

```
void LabCollection_OnHeirloomNotice( int index, int kind )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_lab_collection.nut`

<a id="LabCollection_OnPreviewState"></a>
### LabCollection_OnPreviewState

```
void LabCollection_OnPreviewState( int state )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_lab_collection.nut`

<a id="LabCollection_SetHeirloom"></a>
### LabCollection_SetHeirloom

```
void LabCollection_SetHeirloom( int index )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_lab_collection.nut`

<a id="LabCollection_SetStatus"></a>
### LabCollection_SetStatus

```
void LabCollection_SetStatus( string text, bool warn )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_lab_collection.nut`

<a id="LabLook"></a>
### LabLook

```
struct LabLook
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/lab_heirloom_look.nut`

```
int heirloom = -1
array<string> keys
array<string> labels
string styleConVar
string colorConVar
string customKey
```

<a id="LABLOOK_CYCLE"></a>
### LABLOOK_CYCLE

```
const string LABLOOK_CYCLE = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lab_heirloom_look.nut`

<a id="LabLook_Get"></a>
### LabLook_Get

```
LabLook LabLook_Get( int heirloom )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lab_heirloom_look.nut`
- No keys when the heirloom has nothing to pick.

<a id="LabLook_GetColor"></a>
### LabLook_GetColor

```
vector LabLook_GetColor( LabLook look )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lab_heirloom_look.nut`

<a id="LabLook_Index"></a>
### LabLook_Index

```
int LabLook_Index( LabLook look )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lab_heirloom_look.nut`
- The picked key, or -1 for a free colour that matches no preset.

<a id="LabLook_Pick"></a>
### LabLook_Pick

```
void LabLook_Pick( LabLook look, int index )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lab_heirloom_look.nut`

<a id="LabLook_SetColor"></a>
### LabLook_SetColor

```
void LabLook_SetColor( LabLook look, vector color )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lab_heirloom_look.nut`

<a id="LabLook_Skin"></a>
### LabLook_Skin

```
int LabLook_Skin( LabLook look )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lab_heirloom_look.nut`

<a id="LabLook_TakesColor"></a>
### LabLook_TakesColor

```
bool LabLook_TakesColor( LabLook look )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lab_heirloom_look.nut`

<a id="LabLook_Tint"></a>
### LabLook_Tint

```
string LabLook_Tint( LabLook look )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lab_heirloom_look.nut`
- "r g b" for the preview model, or "cycle".

<a id="LabPlayer_SetInfiniteAbilities"></a>
### LabPlayer_SetInfiniteAbilities

```
void LabPlayer_SetInfiniteAbilities( bool enable )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_lab_player.nut`

<a id="LabPlayer_SetModifierBits"></a>
### LabPlayer_SetModifierBits

```
void LabPlayer_SetModifierBits( int bitfield )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_lab_player.nut`

<a id="LabRecorder_AddSlot"></a>
### LabRecorder_AddSlot

```
void LabRecorder_AddSlot( int idx, int durationTenth, string name, string loadout )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_lab_recorder.nut`

<a id="LabRecorder_ClearSlots"></a>
### LabRecorder_ClearSlots

```
void LabRecorder_ClearSlots(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_lab_recorder.nut`
- The list is rebuilt from a full sync: ClearSlots, one AddSlot per recording.

<a id="LabRecorder_Enabled"></a>
### LabRecorder_Enabled

```
bool LabRecorder_Enabled(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_lab_recorder.nut`

<a id="LabRecorder_SetHints"></a>
### LabRecorder_SetHints

```
void LabRecorder_SetHints( bool shown )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_lab_recorder.nut`

<a id="LabRecorder_SetRecording"></a>
### LabRecorder_SetRecording

```
void LabRecorder_SetRecording( bool recording )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_lab_recorder.nut`

<a id="LabRecorder_SetState"></a>
### LabRecorder_SetState

```
void LabRecorder_SetState( int count, int loopFlag, int rateTenth )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_lab_recorder.nut`

<a id="LabTargets_SetState"></a>
### LabTargets_SetState

```
void LabTargets_SetState( bool hit, bool shot, bool kill, bool dynStats, bool reconBars, int durationSec, bool straferGod, int strafeSpeedTenth, int dummyShield, int straferBody, int straferLegendIdx, bool highlight = true, bool straferFire = false, int straferAim = 50, int strafeTime = 38, bool fixedSpawn = false, bool strafing = true, bool straferHard = false, int preset = 0, int straferSlots = 0, int straferCrouch = 0 )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_lab_targets.nut`
- Server -> client -> UI: reconcile the toggle labels with server truth.

<a id="LaunchMP"></a>
### LaunchMP

```
void LaunchMP(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_main.nut`

<a id="LayoutCharacterButtons"></a>
### LayoutCharacterButtons

```
void LayoutCharacterButtons( array< array<var> > buttonRows )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/clui_menus.nut`

<a id="Leaderboard_Clear"></a>
### Leaderboard_Clear

```
void Leaderboard_Clear(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/FlowstateLeaderboard/leaderboard.nut`

<a id="Leaderboard_ReceivePlayerData"></a>
### Leaderboard_ReceivePlayerData

```
void Leaderboard_ReceivePlayerData( string name, int score, int kills, int deaths, float kd, int damage, int latency, int isLocal, int muted = 0, int input = -1 )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/FlowstateLeaderboard/leaderboard.nut`

<a id="Leaderboard_Refresh"></a>
### Leaderboard_Refresh

```
void Leaderboard_Refresh(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/FlowstateLeaderboard/leaderboard.nut`

<a id="Leaderboard_SetCardData"></a>
### Leaderboard_SetCardData

```
void Leaderboard_SetCardData( string name, int charGuid, int skinGuid, int frameGuid, int careerKills, int careerDeaths )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/FlowstateLeaderboard/leaderboard.nut`

<a id="Leaderboard_SetChallengeInbox"></a>
### Leaderboard_SetChallengeInbox

```
void Leaderboard_SetChallengeInbox( string a, string b, string c )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/FlowstateLeaderboard/leaderboard.nut`

<a id="Leaderboard_SetChallengePrompt"></a>
### Leaderboard_SetChallengePrompt

```
void Leaderboard_SetChallengePrompt( string prompt, int extra, string outgoing )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/FlowstateLeaderboard/leaderboard.nut`

<a id="Leaderboard_SetGamemode"></a>
### Leaderboard_SetGamemode

```
void Leaderboard_SetGamemode( string gamemode )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/FlowstateLeaderboard/leaderboard.nut`

<a id="Leaderboard_SetMuted"></a>
### Leaderboard_SetMuted

```
void Leaderboard_SetMuted( string name, int muted )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/FlowstateLeaderboard/leaderboard.nut`

<a id="Leaderboard_SetPlayerStreak"></a>
### Leaderboard_SetPlayerStreak

```
void Leaderboard_SetPlayerStreak( string playerName, int winStreak )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/FlowstateLeaderboard/leaderboard.nut`

<a id="Leaderboard_SetRoundEndMode"></a>
### Leaderboard_SetRoundEndMode

```
void Leaderboard_SetRoundEndMode( int on )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/FlowstateLeaderboard/leaderboard.nut`
- The board blurs only itself (ScreenBlur is the board-sized SDK RUI), so round-end mode needs no blur suppression: the podium is sharp either way.

<a id="Leaderboard_SetRoundTimer"></a>
### Leaderboard_SetRoundTimer

```
void Leaderboard_SetRoundTimer( string timerText )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/FlowstateLeaderboard/leaderboard.nut`

<a id="Leaderboard_SetTransitionLock"></a>
### Leaderboard_SetTransitionLock

```
void Leaderboard_SetTransitionLock( int on )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/FlowstateLeaderboard/leaderboard.nut`

<a id="LeaderboardCardData"></a>
### LeaderboardCardData

```
struct LeaderboardCardData
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/FlowstateLeaderboard/leaderboard.nut`
- Banner data arrives keyed by name because the row order is not settled until the refresh sorts and filters.

```
int charGuid = 0
int skinGuid = 0
int frameGuid = 0
int careerKills = -1
int careerDeaths = -1
```

<a id="LeaderboardEntry"></a>
### LeaderboardEntry

```
struct LeaderboardEntry
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/FlowstateLeaderboard/leaderboard.nut`

```
string name
int score
int kills
int deaths
float kd
int damage
int latency
bool isLocal
int winStreak = 0
bool muted = false
int input = -1
bool hasCard = false
int charGuid = 0
int skinGuid = 0
int frameGuid = 0
int careerKills = -1
int careerDeaths = -1
```

<a id="LeaveCustomMatchDialog"></a>
### LeaveCustomMatchDialog

```
void LeaveCustomMatchDialog(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_dialog.nut`

<a id="LeaveDialog"></a>
### LeaveDialog

```
void LeaveDialog(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_dialog.nut`

<a id="LeaveMatch"></a>
### LeaveMatch

```
void LeaveMatch(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_matchmaking_utility.nut`

<a id="LeaveMatch_ResetInitiated"></a>
### LeaveMatch_ResetInitiated

```
void LeaveMatch_ResetInitiated(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_matchmaking_utility.nut`

<a id="LeaveMatch_WasInitiated"></a>
### LeaveMatch_WasInitiated

```
bool LeaveMatch_WasInitiated(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_matchmaking_utility.nut`

<a id="LeaveMatchAndParty"></a>
### LeaveMatchAndParty

```
void LeaveMatchAndParty(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_matchmaking_utility.nut`

<a id="LeaveMatchWithConnectingStatusOrFallbackDialog"></a>
### LeaveMatchWithConnectingStatusOrFallbackDialog

```
void LeaveMatchWithConnectingStatusOrFallbackDialog(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_dialog.nut`

<a id="LeaveMatchWithDialog"></a>
### LeaveMatchWithDialog

```
void LeaveMatchWithDialog(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_dialog.nut`

<a id="LeaveParty"></a>
### LeaveParty

```
void LeaveParty(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_matchmaking_utility.nut`

<a id="LeavePartyDialog"></a>
### LeavePartyDialog

```
void LeavePartyDialog(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_dialog.nut`

<a id="LEFT"></a>
### LEFT

```
const int LEFT = 0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/ui_vscript.gnut`

<a id="LoadingScreenHints_ClientToUI_GetHintsData"></a>
### LoadingScreenHints_ClientToUI_GetHintsData

```
void LoadingScreenHints_ClientToUI_GetHintsData(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/sh_loadingscreen_hints.nut`

<a id="LoadingScreenHints_UIToClient_UpdateHintsRui"></a>
### LoadingScreenHints_UIToClient_UpdateHintsRui

```
void LoadingScreenHints_UIToClient_UpdateHintsRui( int index, string title, string description, asset image )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/sh_loadingscreen_hints.nut`

<a id="LoadLorePagesFromDataTable"></a>
### LoadLorePagesFromDataTable

```
array<LorePage> LoadLorePagesFromDataTable( asset dtAsset )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_lore_reader.nut`

<a id="LoadoutSelectionMenu_CloseLoadoutMenu"></a>
### LoadoutSelectionMenu_CloseLoadoutMenu

```
void LoadoutSelectionMenu_CloseLoadoutMenu(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_loadout_selection.nut`

<a id="LoadoutSelectionMenu_GetLoadoutButtonByIndex"></a>
### LoadoutSelectionMenu_GetLoadoutButtonByIndex

```
var LoadoutSelectionMenu_GetLoadoutButtonByIndex( int loadoutIndex )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_loadout_selection.nut`

<a id="LoadoutSelectionMenu_GetWeaponElementByIndex"></a>
### LoadoutSelectionMenu_GetWeaponElementByIndex

```
var LoadoutSelectionMenu_GetWeaponElementByIndex( int loadoutIndex, int weaponIndex )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_loadout_selection.nut`

<a id="LoadoutSelectionMenu_InitLoadoutMenu"></a>
### LoadoutSelectionMenu_InitLoadoutMenu

```
void LoadoutSelectionMenu_InitLoadoutMenu( var newMenuArg )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_loadout_selection.nut`

<a id="LoadoutSelectionMenu_IsLoadoutMenuOpen"></a>
### LoadoutSelectionMenu_IsLoadoutMenuOpen

```
bool LoadoutSelectionMenu_IsLoadoutMenuOpen(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_loadout_selection.nut`

<a id="LoadoutSelectionMenu_IsLoadoutSelectionAvailable"></a>
### LoadoutSelectionMenu_IsLoadoutSelectionAvailable

```
bool LoadoutSelectionMenu_IsLoadoutSelectionAvailable(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_loadout_selection.nut`

<a id="LoadoutSelectionMenu_OnLoadoutSelectClick"></a>
### LoadoutSelectionMenu_OnLoadoutSelectClick

```
void LoadoutSelectionMenu_OnLoadoutSelectClick( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_loadout_selection.nut`

<a id="LoadoutSelectionMenu_OpenLoadoutMenu"></a>
### LoadoutSelectionMenu_OpenLoadoutMenu

```
void LoadoutSelectionMenu_OpenLoadoutMenu( bool isBrowseMode )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_loadout_selection.nut`

<a id="LoadoutSelectionMenu_RequestOpenLoadoutMenu"></a>
### LoadoutSelectionMenu_RequestOpenLoadoutMenu

```
void LoadoutSelectionMenu_RequestOpenLoadoutMenu( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_loadout_selection.nut`

<a id="LoadoutSelectionMenu_ResetLoadoutButtons"></a>
### LoadoutSelectionMenu_ResetLoadoutButtons

```
void LoadoutSelectionMenu_ResetLoadoutButtons(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_loadout_selection.nut`

<a id="LoadoutSelectionMenu_UpdateLoadouts"></a>
### LoadoutSelectionMenu_UpdateLoadouts

```
void LoadoutSelectionMenu_UpdateLoadouts(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_loadout_selection.nut`

<a id="LoadoutSelectionOptics_CancelButton_Activate"></a>
### LoadoutSelectionOptics_CancelButton_Activate

```
void LoadoutSelectionOptics_CancelButton_Activate( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/loadoutselection_select_optic.nut`

<a id="LoadoutSelectionOptics_InitSelectOpticDialog"></a>
### LoadoutSelectionOptics_InitSelectOpticDialog

```
void LoadoutSelectionOptics_InitSelectOpticDialog( var newMenuArg )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/loadoutselection_select_optic.nut`

<a id="LOADSCREEN_FINISHED_MAX_WAIT_TIME"></a>
### LOADSCREEN_FINISHED_MAX_WAIT_TIME

```
const float LOADSCREEN_FINISHED_MAX_WAIT_TIME = 5.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/_menus.nut`

<a id="LoadscreenPreviewMenu_SetLoadscreenToPreview"></a>
### LoadscreenPreviewMenu_SetLoadscreenToPreview

```
void LoadscreenPreviewMenu_SetLoadscreenToPreview( ItemFlavor loadscreen )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_loadscreen_preview.nut`

<a id="Lobby_AdjustBlackBarsFrameToMaxSize"></a>
### Lobby_AdjustBlackBarsFrameToMaxSize

```
void Lobby_AdjustBlackBarsFrameToMaxSize( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_lobby.nut`

<a id="Lobby_AdjustScreenFrameToMaxSize"></a>
### Lobby_AdjustScreenFrameToMaxSize

```
void Lobby_AdjustScreenFrameToMaxSize( var elm, bool center = false )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_lobby.nut`

<a id="Lobby_EnableMinimapCoordsOnConnect"></a>
### Lobby_EnableMinimapCoordsOnConnect

```
void Lobby_EnableMinimapCoordsOnConnect( string name )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_lobby.nut`

<a id="LOBBY_EVENT_TAB_WIDTH"></a>
### LOBBY_EVENT_TAB_WIDTH

```
const int LOBBY_EVENT_TAB_WIDTH = 170
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/menu_lobby.nut`

<a id="Lobby_IsInputBlocked"></a>
### Lobby_IsInputBlocked

```
bool Lobby_IsInputBlocked( int inputID )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_lobby.nut`

<a id="Lobby_IsPlaylistAvailable"></a>
### Lobby_IsPlaylistAvailable

```
bool Lobby_IsPlaylistAvailable( string playlistName )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_lobby_playlist_utility.nut`

<a id="LOBBY_MENU_MAX_WIDTH"></a>
### LOBBY_MENU_MAX_WIDTH

```
const int LOBBY_MENU_MAX_WIDTH = 2700
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/menu_lobby.nut`

<a id="Lobby_MovePopupMessage"></a>
### Lobby_MovePopupMessage

```
void Lobby_MovePopupMessage( int tabIndex, float additionalOffsetFrac = 0.0 )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="Lobby_OnGamemodeSelectClose"></a>
### Lobby_OnGamemodeSelectClose

```
void Lobby_OnGamemodeSelectClose(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="Lobby_OnProgressionTrayClose"></a>
### Lobby_OnProgressionTrayClose

```
void Lobby_OnProgressionTrayClose(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="Lobby_OnProgressionTrayOpen"></a>
### Lobby_OnProgressionTrayOpen

```
void Lobby_OnProgressionTrayOpen(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="LOBBY_PLAY_TAB_WIDTH"></a>
### LOBBY_PLAY_TAB_WIDTH

```
const int LOBBY_PLAY_TAB_WIDTH = 145
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/menu_lobby.nut`

<a id="Lobby_ResetAreLobbyButtonsUpdating"></a>
### Lobby_ResetAreLobbyButtonsUpdating

```
void Lobby_ResetAreLobbyButtonsUpdating(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="LOBBY_SEASONAL_TAB_WIDTH"></a>
### LOBBY_SEASONAL_TAB_WIDTH

```
const int LOBBY_SEASONAL_TAB_WIDTH = 235
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/menu_lobby.nut`

<a id="Lobby_ShowBattlePassPopup"></a>
### Lobby_ShowBattlePassPopup

```
bool Lobby_ShowBattlePassPopup( bool forceShow = false )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="Lobby_ShowCallToActionPopup"></a>
### Lobby_ShowCallToActionPopup

```
void Lobby_ShowCallToActionPopup( bool challengesOnly )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="Lobby_ShowHeirloomShopPopup"></a>
### Lobby_ShowHeirloomShopPopup

```
bool Lobby_ShowHeirloomShopPopup( bool forceShow = false )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="Lobby_ShowLegendsTokenPopup"></a>
### Lobby_ShowLegendsTokenPopup

```
bool Lobby_ShowLegendsTokenPopup( bool forceShow = false )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="Lobby_ShowStoryEventAutoplayDialoguePopup"></a>
### Lobby_ShowStoryEventAutoplayDialoguePopup

```
bool Lobby_ShowStoryEventAutoplayDialoguePopup( bool forceShow = false )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="Lobby_ShowStoryEventChallengesPopup"></a>
### Lobby_ShowStoryEventChallengesPopup

```
bool Lobby_ShowStoryEventChallengesPopup( bool forceShow = false )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="Lobby_ShowTab"></a>
### Lobby_ShowTab

```
bool Lobby_ShowTab( string panelName )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_play.nut`

<a id="LOBBY_STORE_MENU_MAX_WIDTH"></a>
### LOBBY_STORE_MENU_MAX_WIDTH

```
const int LOBBY_STORE_MENU_MAX_WIDTH = 2224
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/menu_lobby.nut`

<a id="Lobby_UpdateLoadscreenFromPlaylist"></a>
### Lobby_UpdateLoadscreenFromPlaylist

```
void Lobby_UpdateLoadscreenFromPlaylist(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="Lobby_UpdatePlayPanelPlaylists"></a>
### Lobby_UpdatePlayPanelPlaylists

```
void Lobby_UpdatePlayPanelPlaylists(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="Lobby_UpdateSelectedPlaylistUsingUISlot"></a>
### Lobby_UpdateSelectedPlaylistUsingUISlot

```
void Lobby_UpdateSelectedPlaylistUsingUISlot( string previousPlaylist )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_lobby.nut`

<a id="LobbyMenu_IsDefaultTabOpen"></a>
### LobbyMenu_IsDefaultTabOpen

```
bool LobbyMenu_IsDefaultTabOpen(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_lobby.nut`

<a id="LobbyMenu_OpenDefaultTab"></a>
### LobbyMenu_OpenDefaultTab

```
void LobbyMenu_OpenDefaultTab(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_lobby.nut`

<a id="LobbyMenu_OpenPanelTab"></a>
### LobbyMenu_OpenPanelTab

```
void LobbyMenu_OpenPanelTab( string panelName )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_lobby.nut`

<a id="LobbyPlaylist_ClearPlaylistMods"></a>
### LobbyPlaylist_ClearPlaylistMods

```
void LobbyPlaylist_ClearPlaylistMods(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_lobby_playlist_utility.nut`

<a id="LobbyPlaylist_ClearPlaylists"></a>
### LobbyPlaylist_ClearPlaylists

```
void LobbyPlaylist_ClearPlaylists(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_lobby_playlist_utility.nut`

<a id="LobbyPlaylist_GetCurrentMaxMatchmakingDelayEndTime"></a>
### LobbyPlaylist_GetCurrentMaxMatchmakingDelayEndTime

```
float LobbyPlaylist_GetCurrentMaxMatchmakingDelayEndTime(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_lobby_playlist_utility.nut`

<a id="LobbyPlaylist_GetPlaylistMods"></a>
### LobbyPlaylist_GetPlaylistMods

```
array< string > LobbyPlaylist_GetPlaylistMods(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_lobby_playlist_utility.nut`

<a id="LobbyPlaylist_GetPlaylists"></a>
### LobbyPlaylist_GetPlaylists

```
array< string > LobbyPlaylist_GetPlaylists(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_lobby_playlist_utility.nut`

<a id="LobbyPlaylist_GetPlaylistState"></a>
### LobbyPlaylist_GetPlaylistState

```
int LobbyPlaylist_GetPlaylistState( string playlistName )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_lobby_playlist_utility.nut`

<a id="LobbyPlaylist_GetPlaylistStateString"></a>
### LobbyPlaylist_GetPlaylistStateString

```
string LobbyPlaylist_GetPlaylistStateString( int playlistState )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_lobby_playlist_utility.nut`

<a id="LobbyPlaylist_GetSelectedPlaylist"></a>
### LobbyPlaylist_GetSelectedPlaylist

```
string LobbyPlaylist_GetSelectedPlaylist(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_lobby_playlist_utility.nut`

<a id="LobbyPlaylist_GetSelectedPlaylistExpectedSquadSize"></a>
### LobbyPlaylist_GetSelectedPlaylistExpectedSquadSize

```
int LobbyPlaylist_GetSelectedPlaylistExpectedSquadSize(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_lobby_playlist_utility.nut`

<a id="LobbyPlaylist_GetSelectedPlaylistMods"></a>
### LobbyPlaylist_GetSelectedPlaylistMods

```
string LobbyPlaylist_GetSelectedPlaylistMods(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_lobby_playlist_utility.nut`

<a id="LobbyPlaylist_GetSelectedUISlot"></a>
### LobbyPlaylist_GetSelectedUISlot

```
string LobbyPlaylist_GetSelectedUISlot(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_lobby_playlist_utility.nut`

<a id="LobbyPlaylist_Init"></a>
### LobbyPlaylist_Init

```
void LobbyPlaylist_Init(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_lobby_playlist_utility.nut`

<a id="LobbyPlaylist_IsTournamentMatchmaking"></a>
### LobbyPlaylist_IsTournamentMatchmaking

```
bool LobbyPlaylist_IsTournamentMatchmaking(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_lobby_playlist_utility.nut`

<a id="LobbyPlaylist_SetCurrentMaxMatchmakingDelayEndTime"></a>
### LobbyPlaylist_SetCurrentMaxMatchmakingDelayEndTime

```
void LobbyPlaylist_SetCurrentMaxMatchmakingDelayEndTime( float currentMaxMatchmakingDelayEndTime )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_lobby_playlist_utility.nut`

<a id="LobbyPlaylist_SetPlaylistMods"></a>
### LobbyPlaylist_SetPlaylistMods

```
void LobbyPlaylist_SetPlaylistMods( array< string > playlistMods )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_lobby_playlist_utility.nut`

<a id="LobbyPlaylist_SetPlaylists"></a>
### LobbyPlaylist_SetPlaylists

```
void LobbyPlaylist_SetPlaylists( array< string > playlists )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_lobby_playlist_utility.nut`

<a id="LobbyPlaylist_SetSelectedPlaylist"></a>
### LobbyPlaylist_SetSelectedPlaylist

```
void LobbyPlaylist_SetSelectedPlaylist( string playlistName )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_lobby_playlist_utility.nut`

<a id="LobbyPlaylist_SetSelectedPlaylistMods"></a>
### LobbyPlaylist_SetSelectedPlaylistMods

```
void LobbyPlaylist_SetSelectedPlaylistMods( string playlistMods )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_lobby_playlist_utility.nut`

<a id="LobbyPlaylist_SetSelectedUISlot"></a>
### LobbyPlaylist_SetSelectedUISlot

```
void LobbyPlaylist_SetSelectedUISlot( string UiSlot )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_lobby_playlist_utility.nut`

<a id="LobbyPlaylist_UpdateCurrentMaxMatchmakingDelayEndTime"></a>
### LobbyPlaylist_UpdateCurrentMaxMatchmakingDelayEndTime

```
void LobbyPlaylist_UpdateCurrentMaxMatchmakingDelayEndTime(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_lobby_playlist_utility.nut`

<a id="LobbyPopup"></a>
### LobbyPopup

```
struct LobbyPopup
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/menu_lobby.nut`

```
bool functionref( int inputID ) checkBlocksInput
bool functionref( int inputID ) handleInput
void functionref() onClose
```

<a id="LobbyStageSwitching_UpdateFriendsButtons"></a>
### LobbyStageSwitching_UpdateFriendsButtons

```
void LobbyStageSwitching_UpdateFriendsButtons( int teamSize )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="LOBFS_ACCENT"></a>
### LOBFS_ACCENT

```
const vector LOBFS_ACCENT = < 244, 189, 42 >
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_common.nut`

<a id="LobFs_Bind"></a>
### LobFs_Bind

```
void LobFs_Bind( var owner, string name, void functionref( var ) handler )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_common.nut`

<a id="LobFs_Black"></a>
### LobFs_Black

```
void LobFs_Black( var rui, string name, float a )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_common.nut`

<a id="LobFs_Button"></a>
### LobFs_Button

```
void LobFs_Button( var rui, string bg, string edge, bool selected, bool hover )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_common.nut`
- Fill plus 1 px edge for a flat button in the lobby style: selected is white, otherwise dark with a faint edge that brightens on hover.

<a id="LobFs_ChangedCount"></a>
### LobFs_ChangedCount

```
int LobFs_ChangedCount( string playlist )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_common.nut`

<a id="LobFs_Clear"></a>
### LobFs_Clear

```
void LobFs_Clear( var rui, string name )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_common.nut`

<a id="LobFs_Col"></a>
### LobFs_Col

```
void LobFs_Col( var rui, string name, vector rgb, float a )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_common.nut`

<a id="LobFs_EntryText"></a>
### LobFs_EntryText

```
string LobFs_EntryText( var entry )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_common.nut`

<a id="LobFs_FamilyTitle"></a>
### LobFs_FamilyTitle

```
string LobFs_FamilyTitle( LobFsFamily f )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_common.nut`

<a id="LobFs_Field"></a>
### LobFs_Field

```
string LobFs_Field( array<string> parts, int idx )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_common.nut`

<a id="LobFs_Fit"></a>
### LobFs_Fit

```
string LobFs_Fit( string text, int maxChars )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_common.nut`

<a id="LobFs_Float"></a>
### LobFs_Float

```
float LobFs_Float( string s )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_common.nut`

<a id="LobFs_Frame"></a>
### LobFs_Frame

```
void LobFs_Frame( var rui, string prefix, float x, float y, float w, float h )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_common.nut`

<a id="LobFs_GroupIndex"></a>
### LobFs_GroupIndex

```
int LobFs_GroupIndex( string group )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_common.nut`

<a id="LobFs_GroupLabel"></a>
### LobFs_GroupLabel

```
string LobFs_GroupLabel( int group )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_common.nut`

<a id="LobFs_Head"></a>
### LobFs_Head

```
string LobFs_Head( string text, int maxUnits )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_common.nut`
- The longest prefix no wider than maxUnits, cut on a character boundary.

<a id="LobFs_Hide"></a>
### LobFs_Hide

```
void LobFs_Hide( var rui, string prefix )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_common.nut`

<a id="LobFs_HideFrame"></a>
### LobFs_HideFrame

```
void LobFs_HideFrame( var rui, string prefix )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_common.nut`

<a id="LobFs_Hints"></a>
### LobFs_Hints

```
void LobFs_Hints( var rui, array<string> keys, array<string> labels )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_common.nut`
- Key hints, right-aligned on the hint line; up to LOBL_HINTS.

<a id="LobFs_IndexOf"></a>
### LobFs_IndexOf

```
int LobFs_IndexOf( var owner, var button, string prefix, int count )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_common.nut`

<a id="LobFs_Initials"></a>
### LobFs_Initials

```
string LobFs_Initials( string name )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_common.nut`

<a id="LOBFS_INK"></a>
### LOBFS_INK

```
const vector LOBFS_INK = < 14, 15, 17 >
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_common.nut`

<a id="LobFs_Int"></a>
### LobFs_Int

```
int LobFs_Int( string s )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_common.nut`

<a id="LobFs_Join"></a>
### LobFs_Join

```
string LobFs_Join( array<string> parts, string sep )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_common.nut`
- Match settings

<a id="LobFs_LoadFamilies"></a>
### LobFs_LoadFamilies

```
array<LobFsFamily> LobFs_LoadFamilies(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_common.nut`
- Mode catalog

<a id="LobFs_LoadSettings"></a>
### LobFs_LoadSettings

```
array<LobFsSetting> LobFs_LoadSettings( string playlist )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_common.nut`

<a id="LobFs_Loc"></a>
### LobFs_Loc

```
string LobFs_Loc( string text )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_common.nut`
- A '#TOKEN' resolves through localization; anything else is shown as written.

<a id="LobFs_MapName"></a>
### LobFs_MapName

```
string LobFs_MapName( LobFsVariant v )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_common.nut`

<a id="LobFs_OpenLocalMatch"></a>
### LobFs_OpenLocalMatch

```
void LobFs_OpenLocalMatch(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_common.nut`

<a id="LobFs_PickedFamily"></a>
### LobFs_PickedFamily

```
int LobFs_PickedFamily( array<LobFsFamily> fams )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_common.nut`

<a id="LobFs_PickedVariant"></a>
### LobFs_PickedVariant

```
int LobFs_PickedVariant( LobFsFamily f )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_common.nut`

<a id="LobFs_PickFamily"></a>
### LobFs_PickFamily

```
void LobFs_PickFamily( LobFsFamily f )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_common.nut`

<a id="LobFs_PickMap"></a>
### LobFs_PickMap

```
void LobFs_PickMap( LobFsFamily f, LobFsVariant v )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_common.nut`

<a id="LobFs_Plain"></a>
### LobFs_Plain

```
string LobFs_Plain( string text )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_common.nut`
- No leading '#' (localization lookup) and no '%' (RUI escapes) in display text.

<a id="LOBFS_PRIMARY"></a>
### LOBFS_PRIMARY

```
const vector LOBFS_PRIMARY = < 218, 41, 42 >
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_common.nut`

<a id="LOBFS_PRIMARY_HOVER"></a>
### LOBFS_PRIMARY_HOVER

```
const vector LOBFS_PRIMARY_HOVER = < 240, 57, 58 >
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_common.nut`

<a id="LobFs_Pt"></a>
### LobFs_Pt

```
vector LobFs_Pt( float x, float y )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_common.nut`
- RUI args

<a id="LobFs_Quad"></a>
### LobFs_Quad

```
void LobFs_Quad( var rui, string prefix, float x, float y, float w, float h )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_common.nut`

<a id="LOBFS_RED"></a>
### LOBFS_RED

```
const vector LOBFS_RED = < 232, 85, 62 >
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_common.nut`

<a id="LOBFS_RED_SOFT"></a>
### LOBFS_RED_SOFT

```
const vector LOBFS_RED_SOFT = < 240, 138, 120 >
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_common.nut`

<a id="LobFs_ResetSettings"></a>
### LobFs_ResetSettings

```
void LobFs_ResetSettings( string playlist )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_common.nut`

<a id="LobFs_RetryMatch"></a>
### LobFs_RetryMatch

```
void LobFs_RetryMatch(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_common.nut`

<a id="LobFs_SettingIsBool"></a>
### LobFs_SettingIsBool

```
bool LobFs_SettingIsBool( LobFsSetting s )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_common.nut`

<a id="LobFs_SettingStep"></a>
### LobFs_SettingStep

```
void LobFs_SettingStep( string playlist, LobFsSetting s, int dir )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_common.nut`

<a id="LobFs_SettingText"></a>
### LobFs_SettingText

```
string LobFs_SettingText( string playlist, LobFsSetting s )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_common.nut`

<a id="LobFs_SettingValue"></a>
### LobFs_SettingValue

```
string LobFs_SettingValue( string playlist, LobFsSetting s )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_common.nut`
- The value the next match uses: the player's pick when it is still valid for this mode, else the mode's own default.

<a id="LobFs_Short"></a>
### LobFs_Short

```
string LobFs_Short( string title )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_common.nut`
- Tile text for a mode: short names as written, longer ones by initials.

<a id="LobFs_Split"></a>
### LobFs_Split

```
array<string> LobFs_Split( string rec )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_common.nut`
- Text

<a id="LobFs_StartMatch"></a>
### LobFs_StartMatch

```
string LobFs_StartMatch( LobFsFamily f, LobFsVariant v )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_common.nut`
- Local match Starts the picked mode on a local server; the native side validates every value again. Returns "" when it started, else the refusal (also shown on the card).

<a id="LobFs_TextPos"></a>
### LobFs_TextPos

```
void LobFs_TextPos( var rui, string name, float x, float y )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_common.nut`

<a id="LobFs_TextW"></a>
### LobFs_TextW

```
float LobFs_TextW( string text, float size, bool bold, bool head )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_common.nut`

<a id="LobFs_TileRgb"></a>
### LobFs_TileRgb

```
vector LobFs_TileRgb( int tile )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_common.nut`

<a id="LobFs_Units"></a>
### LobFs_Units

```
int LobFs_Units( string text )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_common.nut`

<a id="LobFs_White"></a>
### LobFs_White

```
void LobFs_White( var rui, string name, float a )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_common.nut`

<a id="LobFs_Wrap"></a>
### LobFs_Wrap

```
string LobFs_Wrap( string text, int width, int maxLines )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_common.nut`

<a id="LobFs_WrapLines"></a>
### LobFs_WrapLines

```
array<string> LobFs_WrapLines( string text, int width )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_common.nut`

<a id="LobFsFamily"></a>
### LobFsFamily

```
struct LobFsFamily
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/lobby_fs_common.nut`

```
string id
string group
string title
string blurb
string icon
array<LobFsVariant> variants
```

<a id="LobFsSetting"></a>
### LobFsSetting

```
struct LobFsSetting
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/lobby_fs_common.nut`

```
string key
string kind
string label
float minv
float maxv
string def
array<string> choices
```

<a id="LobFsVariant"></a>
### LobFsVariant

```
struct LobFsVariant
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/lobby_fs_common.nut`

```
string playlist
string map
string mapTitle
string mapName
```

<a id="LOBL_ADV_BODY"></a>
### LOBL_ADV_BODY

```
const float LOBL_ADV_BODY = 0.52
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_ADV_BOLD"></a>
### LOBL_ADV_BOLD

```
const float LOBL_ADV_BOLD = 0.56
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_ADV_HEAD"></a>
### LOBL_ADV_HEAD

```
const float LOBL_ADV_HEAD = 0.5
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_CD_ROW_H"></a>
### LOBL_CD_ROW_H

```
const float LOBL_CD_ROW_H = 64.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_CD_SLOTS"></a>
### LOBL_CD_SLOTS

```
const int LOBL_CD_SLOTS = 10
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_CD_STEP"></a>
### LOBL_CD_STEP

```
const float LOBL_CD_STEP = 70.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_CD_W"></a>
### LOBL_CD_W

```
const float LOBL_CD_W = 620.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_CD_X"></a>
### LOBL_CD_X

```
const float LOBL_CD_X = 72.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_CD_Y0"></a>
### LOBL_CD_Y0

```
const float LOBL_CD_Y0 = 184.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_CR_MAPS"></a>
### LOBL_CR_MAPS

```
const int LOBL_CR_MAPS = 12
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_CR_VIS"></a>
### LOBL_CR_VIS

```
const int LOBL_CR_VIS = 3
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_CS_HERO_H"></a>
### LOBL_CS_HERO_H

```
const float LOBL_CS_HERO_H = 220.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_CS_IW"></a>
### LOBL_CS_IW

```
const float LOBL_CS_IW = 368.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_CS_IX"></a>
### LOBL_CS_IX

```
const float LOBL_CS_IX = 1454.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_CS_Y"></a>
### LOBL_CS_Y

```
const float LOBL_CS_Y = 168.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_CT_PAD"></a>
### LOBL_CT_PAD

```
const float LOBL_CT_PAD = 22.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_CT_R"></a>
### LOBL_CT_R

```
const float LOBL_CT_R = 1400.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_CT_ROWS"></a>
### LOBL_CT_ROWS

```
const int LOBL_CT_ROWS = 12
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_CT_SW_H"></a>
### LOBL_CT_SW_H

```
const float LOBL_CT_SW_H = 30.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_CT_SW_W"></a>
### LOBL_CT_SW_W

```
const float LOBL_CT_SW_W = 56.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LobL_CtRowY"></a>
### LobL_CtRowY

```
float LobL_CtRowY( int i )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_HINT_Y"></a>
### LOBL_HINT_Y

```
const float LOBL_HINT_Y = 1048.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_HINTS"></a>
### LOBL_HINTS

```
const int LOBL_HINTS = 4
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_LM_BAR_W"></a>
### LOBL_LM_BAR_W

```
const float LOBL_LM_BAR_W = 560.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_LM_BAR_Y"></a>
### LOBL_LM_BAR_Y

```
const float LOBL_LM_BAR_Y = 652.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_LM_IX"></a>
### LOBL_LM_IX

```
const float LOBL_LM_IX = 680.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_LM_STEPS"></a>
### LOBL_LM_STEPS

```
const int LOBL_LM_STEPS = 3
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_MA_IW"></a>
### LOBL_MA_IW

```
const float LOBL_MA_IW = 500.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_MA_MAPS"></a>
### LOBL_MA_MAPS

```
const int LOBL_MA_MAPS = 10
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_MA_SETS"></a>
### LOBL_MA_SETS

```
const int LOBL_MA_SETS = 5
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_MS_CARD_W"></a>
### LOBL_MS_CARD_W

```
const float LOBL_MS_CARD_W = 286.5
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_MS_CARDS"></a>
### LOBL_MS_CARDS

```
const int LOBL_MS_CARDS = 12
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_MS_GROUPS"></a>
### LOBL_MS_GROUPS

```
const int LOBL_MS_GROUPS = 3
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_MS_TILE_H"></a>
### LOBL_MS_TILE_H

```
const float LOBL_MS_TILE_H = 106.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LobL_MsCardX"></a>
### LobL_MsCardX

```
float LobL_MsCardX( int i )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LobL_MsCardY"></a>
### LobL_MsCardY

```
float LobL_MsCardY( int i )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_NW_ART_X"></a>
### LOBL_NW_ART_X

```
const float LOBL_NW_ART_X = 611.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_NW_COL_GAP"></a>
### LOBL_NW_COL_GAP

```
const float LOBL_NW_COL_GAP = 48.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_NW_COL_W"></a>
### LOBL_NW_COL_W

```
const float LOBL_NW_COL_W = 505.5
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_NW_ENTRIES"></a>
### LOBL_NW_ENTRIES

```
const int LOBL_NW_ENTRIES = 8
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_NW_LINE_H"></a>
### LOBL_NW_LINE_H

```
const float LOBL_NW_LINE_H = 26.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_NW_LINE_Y0"></a>
### LOBL_NW_LINE_Y0

```
const float LOBL_NW_LINE_Y0 = 290.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_NW_ROWS"></a>
### LOBL_NW_ROWS

```
const int LOBL_NW_ROWS = 21
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_NW_SLOTS"></a>
### LOBL_NW_SLOTS

```
const int LOBL_NW_SLOTS = 42
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_NW_TITLE_Y"></a>
### LOBL_NW_TITLE_Y

```
const float LOBL_NW_TITLE_Y = 238.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_PL_ASIDE_W"></a>
### LOBL_PL_ASIDE_W

```
const float LOBL_PL_ASIDE_W = 420.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_PL_ASIDE_X"></a>
### LOBL_PL_ASIDE_X

```
const float LOBL_PL_ASIDE_X = 1428.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_PL_BROWSE_Y"></a>
### LOBL_PL_BROWSE_Y

```
const float LOBL_PL_BROWSE_Y = 924.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_PL_NEWS_LINES"></a>
### LOBL_PL_NEWS_LINES

```
const int LOBL_PL_NEWS_LINES = 3
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_PL_ROW_GAP"></a>
### LOBL_PL_ROW_GAP

```
const float LOBL_PL_ROW_GAP = 10.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_PL_ROW_H"></a>
### LOBL_PL_ROW_H

```
const float LOBL_PL_ROW_H = 56.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_PL_ROWS"></a>
### LOBL_PL_ROWS

```
const int LOBL_PL_ROWS = 4
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_SD_HERO_H"></a>
### LOBL_SD_HERO_H

```
const float LOBL_SD_HERO_H = 200.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_SD_IW"></a>
### LOBL_SD_IW

```
const float LOBL_SD_IW = 444.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_SD_IX"></a>
### LOBL_SD_IX

```
const float LOBL_SD_IX = 1376.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_SD_MODS"></a>
### LOBL_SD_MODS

```
const int LOBL_SD_MODS = 4
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_SD_Y"></a>
### LOBL_SD_Y

```
const float LOBL_SD_Y = 168.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_SV_COL_NAME"></a>
### LOBL_SV_COL_NAME

```
const float LOBL_SV_COL_NAME = 148.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_SV_NAME_W"></a>
### LOBL_SV_NAME_W

```
const float LOBL_SV_NAME_W = 498.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_SV_ROWS"></a>
### LOBL_SV_ROWS

```
const int LOBL_SV_ROWS = 10
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_SV_TOOL_H"></a>
### LOBL_SV_TOOL_H

```
const float LOBL_SV_TOOL_H = 52.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_SV_TOOL_Y"></a>
### LOBL_SV_TOOL_Y

```
const float LOBL_SV_TOOL_Y = 168.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LobL_SvRowY"></a>
### LobL_SvRowY

```
float LobL_SvRowY( int i )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_X0"></a>
### LOBL_X0

```
const float LOBL_X0 = 72.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LOBL_X1"></a>
### LOBL_X1

```
const float LOBL_X1 = 1848.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_fs_layout.nut`

<a id="LocalizeAndShortenNumber_Float"></a>
### LocalizeAndShortenNumber_Float

```
string LocalizeAndShortenNumber_Float( float number, int maxDisplayIntegral = 3, int maxDisplayDecimal = 0, bool showMaxDisplayWhenShortened = false, bool showDecimalBelowMaxDisplayIntegral = true )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/clui_menus.nut`

<a id="LocalizeAndShortenNumber_Int"></a>
### LocalizeAndShortenNumber_Int

```
string LocalizeAndShortenNumber_Int( int number, int maxDisplayIntegral = 3, int maxDisplayDecimal = 0, bool showMaxDisplayWhenShortened = false, bool showDecimalBelowMaxDisplayIntegral = true )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/clui_menus.nut`

<a id="LocalizeNumeral"></a>
### LocalizeNumeral

```
string LocalizeNumeral( int n )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/clui_menus.nut`

<a id="LoopSoundForDuration"></a>
### LoopSoundForDuration

```
void LoopSoundForDuration( var menu, string alias, float duration )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menu_utility.nut`

<a id="LorePage"></a>
### LorePage

```
struct LorePage
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/menu_lore_reader.nut`

```
string titleText
string subTitleText
string narratorName
asset narratorPortrait
string dataText
array<string> chatlogText
struct
} sounds
string backgroundRef
bool backgroundIsFull = false
SpeakerLine[3] speakers
```

<a id="LoreReader_GetLastOpenedDataAsset"></a>
### LoreReader_GetLastOpenedDataAsset

```
asset LoreReader_GetLastOpenedDataAsset(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_lore_reader.nut`

<a id="LoreReaderMenu_OpenTo"></a>
### LoreReaderMenu_OpenTo

```
void LoreReaderMenu_OpenTo( asset dtAsset, int chapter )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_lore_reader.nut`

<a id="LoreReaderMenu_OpenToWithNavigateBack"></a>
### LoreReaderMenu_OpenToWithNavigateBack

```
void LoreReaderMenu_OpenToWithNavigateBack( asset dtAsset, void functionref() onNavigatingBackFunc )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_lore_reader.nut`

<a id="MantleBoostFTUEFlow_GetFTUEFFlowStage"></a>
### MantleBoostFTUEFlow_GetFTUEFFlowStage

```
int MantleBoostFTUEFlow_GetFTUEFFlowStage( entity player )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/mantle_boost_ftue_flow.nut`

<a id="MantleBoostFTUEFlow_SetFTUEFlowStage"></a>
### MantleBoostFTUEFlow_SetFTUEFlowStage

```
void MantleBoostFTUEFlow_SetFTUEFlowStage( entity player, int stage )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/mantle_boost_ftue_flow.nut`

<a id="MantleBoostFtueStage"></a>
### MantleBoostFtueStage

```
enum MantleBoostFtueStage
```
- kind script; VM UI; family ui; enum; source `scripts/vscripts/ui/mantle_boost_ftue_flow.nut`

```
PRE_MANTLE_BOOST_PLAYER
MANTLE_BOOSTED_PLAYER
MANTLE_BOOST_ONBOARDED_PLAYER
MANTLE_BOOST_FTUE_STAGE_COUNT
```

<a id="MarkSettingsDirty"></a>
### MarkSettingsDirty

```
void MarkSettingsDirty(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_settings.nut`

<a id="MatchmakingOverlay_InitForHubLevelConnect"></a>
### MatchmakingOverlay_InitForHubLevelConnect

```
void MatchmakingOverlay_InitForHubLevelConnect(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_matchmaking_overlay.nut`

<a id="MatchRequeueLeaveMatchPoll"></a>
### MatchRequeueLeaveMatchPoll

```
void MatchRequeueLeaveMatchPoll(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_matchmaking_overlay.nut`

<a id="MAX_DISPLAYED_MODES"></a>
### MAX_DISPLAYED_MODES

```
const int MAX_DISPLAYED_MODES = 7
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/dialogs/private_match_map_select.nut`

<a id="MAX_STAT_ACCURACY"></a>
### MAX_STAT_ACCURACY

```
const float MAX_STAT_ACCURACY = 100.0
```
- kind script; VM CLIENT, UI; family ui; const; source `scripts/vscripts/ui/sh_weapon_stat_utility.nut`

<a id="MAX_STAT_DAMAGE"></a>
### MAX_STAT_DAMAGE

```
const float MAX_STAT_DAMAGE = 150.0
```
- kind script; VM CLIENT, UI; family ui; const; source `scripts/vscripts/ui/sh_weapon_stat_utility.nut`

<a id="MAX_STAT_FIRE_RATE"></a>
### MAX_STAT_FIRE_RATE

```
const float MAX_STAT_FIRE_RATE = 1100.0
```
- kind script; VM CLIENT, UI; family ui; const; source `scripts/vscripts/ui/sh_weapon_stat_utility.nut`

<a id="MAX_STAT_HANDLING"></a>
### MAX_STAT_HANDLING

```
const float MAX_STAT_HANDLING = 100.0
```
- kind script; VM CLIENT, UI; family ui; const; source `scripts/vscripts/ui/sh_weapon_stat_utility.nut`

<a id="MAX_STAT_HEADSHOT_DAMAGE"></a>
### MAX_STAT_HEADSHOT_DAMAGE

```
const float MAX_STAT_HEADSHOT_DAMAGE = 210.0
```
- kind script; VM CLIENT, UI; family ui; const; source `scripts/vscripts/ui/sh_weapon_stat_utility.nut`

<a id="MAX_STAT_HEADSHOT_SCALE"></a>
### MAX_STAT_HEADSHOT_SCALE

```
const float MAX_STAT_HEADSHOT_SCALE = 2.0
```
- kind script; VM CLIENT, UI; family ui; const; source `scripts/vscripts/ui/sh_weapon_stat_utility.nut`

<a id="MAX_STAT_HIPFIRE"></a>
### MAX_STAT_HIPFIRE

```
const float MAX_STAT_HIPFIRE = 100.0
```
- kind script; VM CLIENT, UI; family ui; const; source `scripts/vscripts/ui/sh_weapon_stat_utility.nut`

<a id="MAX_STAT_LEG_DAMAGE_SCALE"></a>
### MAX_STAT_LEG_DAMAGE_SCALE

```
const float MAX_STAT_LEG_DAMAGE_SCALE = 1.0
```
- kind script; VM CLIENT, UI; family ui; const; source `scripts/vscripts/ui/sh_weapon_stat_utility.nut`

<a id="MAX_STAT_MAG_SIZE"></a>
### MAX_STAT_MAG_SIZE

```
const float MAX_STAT_MAG_SIZE = 65.0
```
- kind script; VM CLIENT, UI; family ui; const; source `scripts/vscripts/ui/sh_weapon_stat_utility.nut`

<a id="MAX_STAT_RELOAD_TIME"></a>
### MAX_STAT_RELOAD_TIME

```
const float MAX_STAT_RELOAD_TIME = 6.0
```
- kind script; VM CLIENT, UI; family ui; const; source `scripts/vscripts/ui/sh_weapon_stat_utility.nut`

<a id="MAX_STOCKPILE_AMMO"></a>
### MAX_STOCKPILE_AMMO

```
const float MAX_STOCKPILE_AMMO = 2000.0
```
- kind script; VM CLIENT, UI; family ui; const; source `scripts/vscripts/ui/sh_weapon_stat_utility.nut`

<a id="MaybeSendPINSettingsEvent"></a>
### MaybeSendPINSettingsEvent

```
void MaybeSendPINSettingsEvent(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_settings.nut`

<a id="MaybeShowAudioDumpDialog"></a>
### MaybeShowAudioDumpDialog

```
bool MaybeShowAudioDumpDialog(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="MenuDef"></a>
### MenuDef

```
struct MenuDef
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/ui_vscript.gnut`

```
var menu
void functionref( var ) initFunc
void functionref() openFunc
void functionref() preCloseFunc
void functionref() closeFunc
void functionref() showFunc
void functionref() hideFunc
void functionref() getTopLevelFunc
void functionref() loseTopLevelFunc
void functionref() navBackFunc
void functionref() inputModeChangedFunc
array<void functionref( var )> thinkFuncs
array<void functionref( var )> openFuncs
array<void functionref( var )> closeFuncs
array<InputDef> footerData
table<int, void functionref( var )> registeredInput
bool hasTabs = false
bool isDialog = false
bool isPopup = false
bool isOverlay = false
DialogData& dialogData
bool isDynamicHeight = false
bool gamepadCursorEnabled = true
bool isSelfClosing = false
bool clearBlur = true
float enterTime
string pin_fromId = ""
table pin_metaData = {}
bool routeContractEnabled = false
string routePrefix = ""
string routeOwnerName = ""
string routeDescription = ""
array<string> routeStaticChildPaths = []
array<string> routeExampleUrls = []
```

<a id="MenuGamepadLayout_Init"></a>
### MenuGamepadLayout_Init

```
void MenuGamepadLayout_Init(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_gamepad_layout.nut`

<a id="MenuLobbyLevelInit"></a>
### MenuLobbyLevelInit

```
void MenuLobbyLevelInit(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_lobby.nut`

<a id="Menus_CanNavigateBack"></a>
### Menus_CanNavigateBack

```
bool Menus_CanNavigateBack(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="Menus_IsNavigateBackDisabled"></a>
### Menus_IsNavigateBackDisabled

```
bool Menus_IsNavigateBackDisabled(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="Menus_SetNavigateBackDisabled"></a>
### Menus_SetNavigateBackDisabled

```
void Menus_SetNavigateBackDisabled( bool disabled )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="Menus_TryNavigateBackHandlers"></a>
### Menus_TryNavigateBackHandlers

```
bool Menus_TryNavigateBackHandlers(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="MenuUtility_Init"></a>
### MenuUtility_Init

```
void MenuUtility_Init(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menu_utility.nut`

<a id="MiniPromo_Start"></a>
### MiniPromo_Start

```
void MiniPromo_Start(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/mini_promo.nut`

<a id="MiniPromo_Stop"></a>
### MiniPromo_Stop

```
void MiniPromo_Stop(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/mini_promo.nut`

<a id="ModeSelectorHighlight"></a>
### ModeSelectorHighlight

```
void ModeSelectorHighlight(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/panel_gamemode_select_public.nut`

<a id="MODSL_ADV_BODY"></a>
### MODSL_ADV_BODY

```
const float MODSL_ADV_BODY = 0.52
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_panel_mods_layout.nut`

<a id="MODSL_ADV_BOLD"></a>
### MODSL_ADV_BOLD

```
const float MODSL_ADV_BOLD = 0.56
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_panel_mods_layout.nut`

<a id="MODSL_ADV_HEAD"></a>
### MODSL_ADV_HEAD

```
const float MODSL_ADV_HEAD = 0.5
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_panel_mods_layout.nut`

<a id="MODSL_CARD_W"></a>
### MODSL_CARD_W

```
const float MODSL_CARD_W = 301.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_panel_mods_layout.nut`

<a id="MODSL_CARDS"></a>
### MODSL_CARDS

```
const int MODSL_CARDS = 8
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_panel_mods_layout.nut`

<a id="ModsL_CardX"></a>
### ModsL_CardX

```
float ModsL_CardX( int i )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_mods_layout.nut`

<a id="ModsL_CardY"></a>
### ModsL_CardY

```
float ModsL_CardY( int i )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_mods_layout.nut`

<a id="MODSL_DL_INFO_X"></a>
### MODSL_DL_INFO_X

```
const float MODSL_DL_INFO_X = 253.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_panel_mods_layout.nut`

<a id="MODSL_DL_NAME_Y"></a>
### MODSL_DL_NAME_Y

```
const float MODSL_DL_NAME_Y = 296.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_panel_mods_layout.nut`

<a id="MODSL_DL_QROWS"></a>
### MODSL_DL_QROWS

```
const int MODSL_DL_QROWS = 6
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_panel_mods_layout.nut`

<a id="MODSL_DL_STATS_Y"></a>
### MODSL_DL_STATS_Y

```
const float MODSL_DL_STATS_Y = 394.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_panel_mods_layout.nut`

<a id="MODSL_DT_CHIP_H"></a>
### MODSL_DT_CHIP_H

```
const float MODSL_DT_CHIP_H = 28.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_panel_mods_layout.nut`

<a id="MODSL_DT_CHIP_Y"></a>
### MODSL_DT_CHIP_Y

```
const float MODSL_DT_CHIP_Y = 540.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_panel_mods_layout.nut`

<a id="MODSL_DT_CHIPS"></a>
### MODSL_DT_CHIPS

```
const int MODSL_DT_CHIPS = 3
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_panel_mods_layout.nut`

<a id="MODSL_DT_DEPS"></a>
### MODSL_DT_DEPS

```
const int MODSL_DT_DEPS = 2
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_panel_mods_layout.nut`

<a id="MODSL_DT_IW"></a>
### MODSL_DT_IW

```
const float MODSL_DT_IW = 444.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_panel_mods_layout.nut`

<a id="MODSL_DT_IX"></a>
### MODSL_DT_IX

```
const float MODSL_DT_IX = 1376.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_panel_mods_layout.nut`

<a id="MODSL_HINT_Y"></a>
### MODSL_HINT_Y

```
const float MODSL_HINT_Y = 1048.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_panel_mods_layout.nut`

<a id="MODSL_HINTS"></a>
### MODSL_HINTS

```
const int MODSL_HINTS = 4
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_panel_mods_layout.nut`

<a id="MODSL_IN_ROW_H"></a>
### MODSL_IN_ROW_H

```
const float MODSL_IN_ROW_H = 76.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_panel_mods_layout.nut`

<a id="MODSL_IN_ROWS"></a>
### MODSL_IN_ROWS

```
const int MODSL_IN_ROWS = 7
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_panel_mods_layout.nut`

<a id="MODSL_ROW_NAME_X"></a>
### MODSL_ROW_NAME_X

```
const float MODSL_ROW_NAME_X = 214.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_panel_mods_layout.nut`

<a id="MODSL_ROW_UPD_R"></a>
### MODSL_ROW_UPD_R

```
const float MODSL_ROW_UPD_R = 1438.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_panel_mods_layout.nut`

<a id="ModsL_RowY"></a>
### ModsL_RowY

```
float ModsL_RowY( int i )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_mods_layout.nut`

<a id="MODSL_SPIN_DOTS"></a>
### MODSL_SPIN_DOTS

```
const int MODSL_SPIN_DOTS = 10
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_panel_mods_layout.nut`

<a id="MODSL_SPIN_X"></a>
### MODSL_SPIN_X

```
const float MODSL_SPIN_X = 696.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_panel_mods_layout.nut`

<a id="MODSL_SPIN_Y"></a>
### MODSL_SPIN_Y

```
const float MODSL_SPIN_Y = 540.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_panel_mods_layout.nut`

<a id="MODSL_STATE_BTN_H"></a>
### MODSL_STATE_BTN_H

```
const float MODSL_STATE_BTN_H = 54.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_panel_mods_layout.nut`

<a id="MODSL_STATE_H"></a>
### MODSL_STATE_H

```
const float MODSL_STATE_H = 420.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_panel_mods_layout.nut`

<a id="MODSL_STATE_PAD"></a>
### MODSL_STATE_PAD

```
const float MODSL_STATE_PAD = 40.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_panel_mods_layout.nut`

<a id="MODSL_STATE_W"></a>
### MODSL_STATE_W

```
const float MODSL_STATE_W = 592.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_panel_mods_layout.nut`

<a id="MODSL_STATE_X"></a>
### MODSL_STATE_X

```
const float MODSL_STATE_X = 72.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_panel_mods_layout.nut`

<a id="MODSL_STATE_Y0"></a>
### MODSL_STATE_Y0

```
const float MODSL_STATE_Y0 = 244.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_panel_mods_layout.nut`

<a id="MODSL_STATE_Y1"></a>
### MODSL_STATE_Y1

```
const float MODSL_STATE_Y1 = 314.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_panel_mods_layout.nut`

<a id="MODSL_STEP_Y"></a>
### MODSL_STEP_Y

```
const float MODSL_STEP_Y = 336.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_panel_mods_layout.nut`

<a id="ModsL_StepW"></a>
### ModsL_StepW

```
float ModsL_StepW( int i )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_mods_layout.nut`

<a id="ModsL_StepX"></a>
### ModsL_StepX

```
float ModsL_StepX( int i )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_mods_layout.nut`

<a id="MODSL_SUB_X"></a>
### MODSL_SUB_X

```
const float MODSL_SUB_X = 624.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_panel_mods_layout.nut`

<a id="MODSL_SUB_Y"></a>
### MODSL_SUB_Y

```
const float MODSL_SUB_Y = 194.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_panel_mods_layout.nut`

<a id="MODSL_TILE_H"></a>
### MODSL_TILE_H

```
const float MODSL_TILE_H = 132.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_panel_mods_layout.nut`

<a id="MODSL_TOAST_H"></a>
### MODSL_TOAST_H

```
const float MODSL_TOAST_H = 44.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_panel_mods_layout.nut`

<a id="MODSL_TOAST_Y"></a>
### MODSL_TOAST_Y

```
const float MODSL_TOAST_Y = 960.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_panel_mods_layout.nut`

<a id="MODSL_X0"></a>
### MODSL_X0

```
const float MODSL_X0 = 72.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_panel_mods_layout.nut`

<a id="MODSL_X1"></a>
### MODSL_X1

```
const float MODSL_X1 = 1848.0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_panel_mods_layout.nut`

<a id="MoveLightsToSceneRef"></a>
### MoveLightsToSceneRef

```
void MoveLightsToSceneRef( entity sceneRef )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="MovementRecorder_UI_Open"></a>
### MovementRecorder_UI_Open

```
void MovementRecorder_UI_Open(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_dev.nut`

<a id="NavigateBack"></a>
### NavigateBack

```
bool NavigateBack( bool useHistory = false )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_navigate.gnut`

<a id="NavigateBrowserBack_OnPressed"></a>
### NavigateBrowserBack_OnPressed

```
void NavigateBrowserBack_OnPressed( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_navigate.gnut`

<a id="NavigateBrowserForward_OnPressed"></a>
### NavigateBrowserForward_OnPressed

```
void NavigateBrowserForward_OnPressed( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_navigate.gnut`

<a id="NavigateTo"></a>
### NavigateTo

```
bool NavigateTo( string url = "", void functionref( string url ) onSuccess = null, void functionref( string url, string reasonCode ) onFailure = null, void functionref( NavigateToFailureResult result ) onDetailedFailure = null )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_navigate.gnut`

<a id="NavigateToFailureResult"></a>
### NavigateToFailureResult

```
struct NavigateToFailureResult
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/ui_route_navigate.gnut`

```
string url = ""
string reasonCode = ""
string fallbackUrl = ""
```

<a id="NavigateToFromExternalSource"></a>
### NavigateToFromExternalSource

```
bool NavigateToFromExternalSource( string url = "", void functionref( string url ) onSuccess = null, void functionref( string url, string reasonCode ) onFailure = null, void functionref( NavigateToFailureResult result ) onDetailedFailure = null )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_navigate.gnut`

<a id="NavigateToNormalizeUrlResult"></a>
### NavigateToNormalizeUrlResult

```
struct NavigateToNormalizeUrlResult
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/ui_route_navigate.gnut`

```
bool success = true
string url = ""
string failureReason = ""
```

<a id="NavToGameplayTabInSettings"></a>
### NavToGameplayTabInSettings

```
void NavToGameplayTabInSettings(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_settings.nut`

<a id="Newness_HasBaseline"></a>
### Newness_HasBaseline

```
bool Newness_HasBaseline(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_newness.nut`

<a id="Newness_IsNew"></a>
### Newness_IsNew

```
bool Newness_IsNew( string key )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_newness.nut`

<a id="Newness_MarkAllSeen"></a>
### Newness_MarkAllSeen

```
void Newness_MarkAllSeen( array<string> keys )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_newness.nut`

<a id="Newness_MarkSeen"></a>
### Newness_MarkSeen

```
void Newness_MarkSeen( string key )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_newness.nut`

<a id="Newness_SetBaseline"></a>
### Newness_SetBaseline

```
void Newness_SetBaseline( array<string> keys )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_newness.nut`
- Called once, on the first load ever, with everything installed at that moment.

<a id="OnDLPromoPakLoaded"></a>
### OnDLPromoPakLoaded

```
void OnDLPromoPakLoaded(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/promoUM.nut`

<a id="OnGRXSeasonUpdate"></a>
### OnGRXSeasonUpdate

```
void OnGRXSeasonUpdate(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_season.nut`

<a id="OnGRXStoreUpdate"></a>
### OnGRXStoreUpdate

```
void OnGRXStoreUpdate(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_store.nut`

<a id="OnPlayerSendFriendRequest"></a>
### OnPlayerSendFriendRequest

```
void OnPlayerSendFriendRequest( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_social.nut`

<a id="OnPlayerUnfriend"></a>
### OnPlayerUnfriend

```
void OnPlayerUnfriend( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_social.nut`

<a id="OnPrivateMatchStateChange"></a>
### OnPrivateMatchStateChange

```
void OnPrivateMatchStateChange( int gameState )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_gamestatus_private_match.nut`

<a id="OnUpgradeTreeEnableNavigation"></a>
### OnUpgradeTreeEnableNavigation

```
void OnUpgradeTreeEnableNavigation( bool isNavigationEnabled )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_survival_quick_inventory_v2.nut`

<a id="OnUserReport"></a>
### OnUserReport

```
void OnUserReport( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_social.nut`

<a id="OnVideoMenu_CanNavigateAway"></a>
### OnVideoMenu_CanNavigateAway

```
bool OnVideoMenu_CanNavigateAway( var panel, int desiredTabIndex )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_video.nut`

<a id="OnViewProfile"></a>
### OnViewProfile

```
void OnViewProfile( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_social.nut`

<a id="OPEN_MYTHIC_LOOTBOX_SIGNAL"></a>
### OPEN_MYTHIC_LOOTBOX_SIGNAL

```
const string OPEN_MYTHIC_LOOTBOX_SIGNAL = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="OpenABDialogFromData"></a>
### OpenABDialogFromData

```
void OpenABDialogFromData( ConfirmDialogData dialogData )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/confirm_dialog.nut`

<a id="OpenApexCupPurchaseRerollDialog"></a>
### OpenApexCupPurchaseRerollDialog

```
void OpenApexCupPurchaseRerollDialog( ItemFlavor reRoll, string cupName, CupEntry entry )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/reroll_dialog.nut`

<a id="OpenAppUpgradeDialog"></a>
### OpenAppUpgradeDialog

```
void OpenAppUpgradeDialog(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_appupgrade.nut`

<a id="OpenArenasRankedInfoPage"></a>
### OpenArenasRankedInfoPage

```
void OpenArenasRankedInfoPage( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_arenas_ranked_info.nut`

<a id="OpenArenasRankedSummary"></a>
### OpenArenasRankedSummary

```
void OpenArenasRankedSummary( bool firstTime )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_post_game_arenas_ranked.nut`

<a id="OpenBattlePassMilestoneDialog"></a>
### OpenBattlePassMilestoneDialog

```
bool OpenBattlePassMilestoneDialog( bool forceShow = false, int tab = ePassMilestoneTab.PREMIUM )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_battlepass_milestone.nut`

<a id="OpenBPPresaleDialog"></a>
### OpenBPPresaleDialog

```
void OpenBPPresaleDialog( bpPresaleOfferData bpPresaleOffers )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_store.nut`

<a id="OpenBridgeConnectDialog"></a>
### OpenBridgeConnectDialog

```
void OpenBridgeConnectDialog(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_bridge_connect.nut`

<a id="OpenCharacterSkillsDialog"></a>
### OpenCharacterSkillsDialog

```
void OpenCharacterSkillsDialog( ItemFlavor character )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/character_skills.nut`

<a id="OpenCharacterUpgradesDialog"></a>
### OpenCharacterUpgradesDialog

```
void OpenCharacterUpgradesDialog( ItemFlavor character )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/character_skills.nut`

<a id="OpenCollectionEventAboutPage"></a>
### OpenCollectionEventAboutPage

```
void OpenCollectionEventAboutPage( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_collection_event_about.nut`

<a id="OpenCollectionEventAboutPageWithEventTabTelemetry"></a>
### OpenCollectionEventAboutPageWithEventTabTelemetry

```
void OpenCollectionEventAboutPageWithEventTabTelemetry( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_collection_event_about.nut`

<a id="OpenCollectionEventAboutPageWithMilestoneStoreTelemetry"></a>
### OpenCollectionEventAboutPageWithMilestoneStoreTelemetry

```
void OpenCollectionEventAboutPageWithMilestoneStoreTelemetry( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_collection_event_about.nut`

<a id="OpenCompactUIRankedInfoMorePage"></a>
### OpenCompactUIRankedInfoMorePage

```
void OpenCompactUIRankedInfoMorePage( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_ranked_info_more.nut`

<a id="OpenConfirmDialogFromData"></a>
### OpenConfirmDialogFromData

```
void OpenConfirmDialogFromData( ConfirmDialogData dialogData )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/confirm_dialog.nut`

<a id="OpenConfirmExitToDesktopDialog"></a>
### OpenConfirmExitToDesktopDialog

```
void OpenConfirmExitToDesktopDialog(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/confirm_exit_to_desktop.nut`

<a id="OpenCupsSummary"></a>
### OpenCupsSummary

```
void OpenCupsSummary(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_post_game_cups.nut`

<a id="OpenDataCenterDialog"></a>
### OpenDataCenterDialog

```
void OpenDataCenterDialog( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_dialog.nut`

<a id="OpenDevMenu"></a>
### OpenDevMenu

```
void OpenDevMenu( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="OpenDialog"></a>
### OpenDialog

```
void OpenDialog( DialogData dialogData )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_dialog.nut`

<a id="OpenDownloadAoCNoticeDialog"></a>
### OpenDownloadAoCNoticeDialog

```
void OpenDownloadAoCNoticeDialog(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/download_aoc_notice.nut`

<a id="OpenErrorDialogThread"></a>
### OpenErrorDialogThread

```
void OpenErrorDialogThread( string errorMessage )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/error.nut`

<a id="OpenEULADialog"></a>
### OpenEULADialog

```
void OpenEULADialog( bool review, var parentMenu = null, var focusItem = null )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_eula_dialog.nut`

<a id="OpenExoticShardsModal"></a>
### OpenExoticShardsModal

```
void OpenExoticShardsModal( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_store.nut`

<a id="OpenFeatureTutorialDialog"></a>
### OpenFeatureTutorialDialog

```
void OpenFeatureTutorialDialog( var button, string feature = "" )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/feature_tutorial.nut`

<a id="OpenGameModeSelectDialog"></a>
### OpenGameModeSelectDialog

```
void OpenGameModeSelectDialog(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="OpenGiftInfoPopUp"></a>
### OpenGiftInfoPopUp

```
void OpenGiftInfoPopUp( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/gift_information_dialog.nut`

<a id="OpenGiftInfoPopUpWithEventTabTelemetry"></a>
### OpenGiftInfoPopUpWithEventTabTelemetry

```
void OpenGiftInfoPopUpWithEventTabTelemetry( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/gift_information_dialog.nut`

<a id="OpenGiftInfoPopUpWithMilestoneStoreTelemetry"></a>
### OpenGiftInfoPopUpWithMilestoneStoreTelemetry

```
void OpenGiftInfoPopUpWithMilestoneStoreTelemetry( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/gift_information_dialog.nut`

<a id="OpenGiftingDialog"></a>
### OpenGiftingDialog

```
void OpenGiftingDialog( GRXScriptOffer offer )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/gift_friend_dialog.nut`

<a id="OpenInGameMenu"></a>
### OpenInGameMenu

```
void OpenInGameMenu( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="OpenLangAoCDialog"></a>
### OpenLangAoCDialog

```
void OpenLangAoCDialog(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_lang_aoc_warn.nut`

<a id="OpenLeaveDialogFromSpectate"></a>
### OpenLeaveDialogFromSpectate

```
void OpenLeaveDialogFromSpectate(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_survival_exit.nut`

<a id="OpenMainMenuServerBrowser"></a>
### OpenMainMenuServerBrowser

```
void OpenMainMenuServerBrowser( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_serverbrowser.nut`

<a id="OpenMapEditorMapPacks"></a>
### OpenMapEditorMapPacks

```
void OpenMapEditorMapPacks(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_mapeditor_models.nut`
- The HUD's map packs key: the browser, opened on the Map packs list.

<a id="OpenMapEditorModelMenu"></a>
### OpenMapEditorModelMenu

```
void OpenMapEditorModelMenu(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_mapeditor_models.nut`

<a id="OpenMatchLeaderboard"></a>
### OpenMatchLeaderboard

```
void OpenMatchLeaderboard(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/FlowstateLeaderboard/leaderboard.nut`

<a id="OpenModsListDialog"></a>
### OpenModsListDialog

```
void OpenModsListDialog( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialog_mods_list.nut`

<a id="OpenOKDialogFromData"></a>
### OpenOKDialogFromData

```
void OpenOKDialogFromData( ConfirmDialogData dialogData )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/confirm_dialog.nut`

<a id="OpenOverlay"></a>
### OpenOverlay

```
void OpenOverlay( var overlay )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="OpenPackInfoDialog"></a>
### OpenPackInfoDialog

```
void OpenPackInfoDialog( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/pack_information_dialog.nut`

<a id="OpenPlaylistTutorialDialog"></a>
### OpenPlaylistTutorialDialog

```
void OpenPlaylistTutorialDialog( string playlist = "" )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/feature_tutorial.nut`

<a id="OpenPostGameBattlePassMenu"></a>
### OpenPostGameBattlePassMenu

```
void OpenPostGameBattlePassMenu( bool firstTime )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_post_game_battlepass.nut`

<a id="OpenPostGameMenu"></a>
### OpenPostGameMenu

```
void OpenPostGameMenu( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_postgame.nut`

<a id="OpenPostGameWeaponTrialCelebrationsMenu"></a>
### OpenPostGameWeaponTrialCelebrationsMenu

```
void OpenPostGameWeaponTrialCelebrationsMenu(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_postgame_weapon_trial_celebrations.nut`

<a id="OpenPrivateMatchGameStatusMenu"></a>
### OpenPrivateMatchGameStatusMenu

```
void OpenPrivateMatchGameStatusMenu( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_gamestatus_private_match.nut`

<a id="OpenPrivateMatchPostGameMenu"></a>
### OpenPrivateMatchPostGameMenu

```
void OpenPrivateMatchPostGameMenu( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_postgame_private_match.nut`

<a id="OpenPrivateMatchSpectCharSelectMenu"></a>
### OpenPrivateMatchSpectCharSelectMenu

```
void OpenPrivateMatchSpectCharSelectMenu( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_private_match_spec_char_select.nut`

<a id="OpenProgressionTray"></a>
### OpenProgressionTray

```
void OpenProgressionTray(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/progression_tray.nut`

<a id="OpenPromoDialogIfNewAfterPakLoadUM"></a>
### OpenPromoDialogIfNewAfterPakLoadUM

```
void OpenPromoDialogIfNewAfterPakLoadUM(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/promoUM.nut`

<a id="OpenPromoDialogIfNewUM"></a>
### OpenPromoDialogIfNewUM

```
void OpenPromoDialogIfNewUM(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/promoUM.nut`

<a id="OpenPromoLink"></a>
### OpenPromoLink

```
void OpenPromoLink( string linkType, string link, string fromPageId = "" )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_promo_data.nut`

<a id="OpenPurchaseCharacterDialogFromTop"></a>
### OpenPurchaseCharacterDialogFromTop

```
void OpenPurchaseCharacterDialogFromTop( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_characters.nut`

<a id="OpenPurchaseRerollDialog"></a>
### OpenPurchaseRerollDialog

```
void OpenPurchaseRerollDialog( ItemFlavor challenge, var sourceButton, var sourceMenu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/reroll_dialog.nut`

<a id="OpenRankedInfoPage"></a>
### OpenRankedInfoPage

```
void OpenRankedInfoPage( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_ranked_info.nut`

<a id="OpenRankedSummary"></a>
### OpenRankedSummary

```
void OpenRankedSummary( bool firstTime )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_post_game_ranked.nut`

<a id="OpenReplaysMenu"></a>
### OpenReplaysMenu

```
void OpenReplaysMenu( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_replays.nut`

<a id="OpenSelectSlotDialog"></a>
### OpenSelectSlotDialog

```
void OpenSelectSlotDialog( array<LoadoutEntry> loadoutEntries, ItemFlavor item, ItemFlavor ornull character, void functionref( int ) equipFunc )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/select_slot.nut`

<a id="OpenSettingsMenu"></a>
### OpenSettingsMenu

```
void OpenSettingsMenu(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_system.nut`

<a id="OpenSurvivalGroundListMenu"></a>
### OpenSurvivalGroundListMenu

```
void OpenSurvivalGroundListMenu(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/survival_ground_list.nut`

<a id="OpenSurvivalInventoryMenu"></a>
### OpenSurvivalInventoryMenu

```
void OpenSurvivalInventoryMenu( int tabIndex = 0 )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_survival_inventory.nut`

<a id="OpenSurvivalInventoryMenuToPanel"></a>
### OpenSurvivalInventoryMenuToPanel

```
void OpenSurvivalInventoryMenuToPanel( string panelName, bool advance )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_survival_inventory.nut`

<a id="OpenSurvivalQuickSwapMenu"></a>
### OpenSurvivalQuickSwapMenu

```
void OpenSurvivalQuickSwapMenu( int groundItemEntIndex )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_survival_quick_swap.nut`

<a id="OpenSystemMenu"></a>
### OpenSystemMenu

```
void OpenSystemMenu(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_system.nut`

<a id="OpenTextEntryDialogFromData"></a>
### OpenTextEntryDialogFromData

```
void OpenTextEntryDialogFromData( ConfirmDialogData dialogData, void functionref( string ) textConfirmationCallback )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/confirm_dialog.nut`

<a id="OpenTwoFactorInfoDialog"></a>
### OpenTwoFactorInfoDialog

```
void OpenTwoFactorInfoDialog( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/gift_information_dialog.nut`

<a id="OpenVCPopUp"></a>
### OpenVCPopUp

```
void OpenVCPopUp( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_store.nut`

<a id="OpenWalletInventoryModal"></a>
### OpenWalletInventoryModal

```
void OpenWalletInventoryModal( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_store.nut`

<a id="OpenWalletModal"></a>
### OpenWalletModal

```
void OpenWalletModal( int defaultTabType )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_store.nut`

<a id="OptionsColor_GetCurrentColor"></a>
### OptionsColor_GetCurrentColor

```
vector OptionsColor_GetCurrentColor( string convar, vector defaultColor )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/options_color_helpers.nut`

<a id="OptionsColor_GetDefaultColor"></a>
### OptionsColor_GetDefaultColor

```
vector OptionsColor_GetDefaultColor( int colorID )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/options_color_helpers.nut`

<a id="OptionsColor_HasColorChanged"></a>
### OptionsColor_HasColorChanged

```
bool OptionsColor_HasColorChanged( vector previousColor, vector currentColor )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/options_color_helpers.nut`

<a id="OptionsColor_HSVToRGB"></a>
### OptionsColor_HSVToRGB

```
vector OptionsColor_HSVToRGB( HSV hsv )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/options_color_helpers.nut`

<a id="OptionsColor_HSVToVector"></a>
### OptionsColor_HSVToVector

```
vector OptionsColor_HSVToVector( HSV hsv )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/options_color_helpers.nut`

<a id="OptionsColor_RGBToHSV"></a>
### OptionsColor_RGBToHSV

```
HSV OptionsColor_RGBToHSV( vector rgb )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/options_color_helpers.nut`

<a id="OptionsColor_UpdateColorSliders"></a>
### OptionsColor_UpdateColorSliders

```
void OptionsColor_UpdateColorSliders( var panel, var H_Slider, var SV_Slider, vector currentColor, float H_Progress, float SV_Progress )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/options_color_helpers.nut`

<a id="OptionsColor_VectorToHSV"></a>
### OptionsColor_VectorToHSV

```
HSV OptionsColor_VectorToHSV( vector vec )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/options_color_helpers.nut`

<a id="PanelDef"></a>
### PanelDef

```
struct PanelDef
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/ui_vscript.gnut`

```
void functionref( var menu ) initFunc
array<void functionref( var panel )> showFuncs
array<void functionref( var panel )> hideFuncs
array<void functionref( var panel, var oldFocus, var newFocus )> focusChangedFuncs
void functionref( var panel ) navUpFunc
void functionref( var panel ) navDownFunc
bool functionref( var panel ) navBackFunc
string tabTitle = " "
array<InputDef> footerData
table<int, void functionref( var )> registeredInput
table<int, bool functionref( var )> panelInputs
bool hasTabs = false
var defaultFocus
bool isActive = false
bool isCurrentlyShown = false
float enterTime
bool panelClearBlur = false
table pin_metaData = {}
string routeFullPath = ""
var routeRootMenu = null
string routeRootPrefix = ""
string routePathSuffix = ""
bool routeContractEnabled = false
string routeContractPrefix = ""
string routeContractOwnerName = ""
string routeContractDescription = ""
array<string> routeStaticChildPaths = []
array<string> routeExampleUrls = []
var routeOwnerRootPanel = null
string routeOwnerRootPrefix = ""
```

<a id="PanelFocusDefault"></a>
### PanelFocusDefault

```
void PanelFocusDefault( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="PartyHasMembers"></a>
### PartyHasMembers

```
bool PartyHasMembers(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_utility.gnut`

<a id="PauseAndHideVideos"></a>
### PauseAndHideVideos

```
void PauseAndHideVideos( int videoPanelContext )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_utility.gnut`

<a id="PCBackButton_Activate"></a>
### PCBackButton_Activate

```
void PCBackButton_Activate( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="PCSwitchTeamsButton_Activate"></a>
### PCSwitchTeamsButton_Activate

```
void PCSwitchTeamsButton_Activate( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="PCToggleSpectateButton_Activate"></a>
### PCToggleSpectateButton_Activate

```
void PCToggleSpectateButton_Activate( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="PieChartData"></a>
### PieChartData

```
struct PieChartData
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/ui_vscript.gnut`

```
array<PieChartEntry> entries
array<int> labelColor = [46, 49, 51, 255]
bool timeBased = false
float sum = 0.0
```

<a id="PieChartEntry"></a>
### PieChartEntry

```
struct PieChartEntry
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/ui_vscript.gnut`

```
string displayName
float numValue
array<int> color = [127, 127, 127, 255]
float fracValue = 0.0
```

<a id="PIN_GetSocialSettings"></a>
### PIN_GetSocialSettings

```
table PIN_GetSocialSettings(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_social.nut`

<a id="PlayInboxButton_SetVisible"></a>
### PlayInboxButton_SetVisible

```
void PlayInboxButton_SetVisible( bool isVisible )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="PlayLobbyCharacterDialogue"></a>
### PlayLobbyCharacterDialogue

```
void PlayLobbyCharacterDialogue( string aliasPart, float delay = 0 )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_dialog.nut`

<a id="PlayPanel_LevelInit"></a>
### PlayPanel_LevelInit

```
void PlayPanel_LevelInit(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="PlayPanel_LevelShutdown"></a>
### PlayPanel_LevelShutdown

```
void PlayPanel_LevelShutdown(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="PlayPanel_OpenModeSelect"></a>
### PlayPanel_OpenModeSelect

```
void PlayPanel_OpenModeSelect(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="PlayPanelUpdate"></a>
### PlayPanelUpdate

```
void PlayPanelUpdate(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="PlayVideoFullScreen"></a>
### PlayVideoFullScreen

```
void PlayVideoFullScreen( string video, string externalAudioFilename = "", bool showCaptions = false )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_utility.gnut`

<a id="PlayVideoMenu"></a>
### PlayVideoMenu

```
void PlayVideoMenu( bool isDialog, VideoPlaySettings settings )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_play_video.nut`

<a id="PlayVideoUsingPanelRect"></a>
### PlayVideoUsingPanelRect

```
void PlayVideoUsingPanelRect( string video, var panel, int videoPanelContext = eVideoPanelContext.UI, bool showCaptions = false, bool loopEnabled = false, bool canBePaused = false )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_utility.gnut`

<a id="PlotKDPointsOnGraph"></a>
### PlotKDPointsOnGraph

```
void PlotKDPointsOnGraph( var menu, int graphIndex, array<float> values, float dottedAverage )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menu_utility.nut`

<a id="PlotPointsOnGraph"></a>
### PlotPointsOnGraph

```
void PlotPointsOnGraph( var menu, int maxPoints, string dotNames, string lineNames, values, graphBounds = null )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menu_utility.nut`

<a id="PopulateMatchRank"></a>
### PopulateMatchRank

```
void PopulateMatchRank( var matchRankRui )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_postgame.nut`

<a id="PostGame_EnableWeaponsTab"></a>
### PostGame_EnableWeaponsTab

```
void PostGame_EnableWeaponsTab( bool enabled )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_postgame.nut`

<a id="PostGame_IsContinueButtonRegistered"></a>
### PostGame_IsContinueButtonRegistered

```
bool PostGame_IsContinueButtonRegistered(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_postgame.nut`

<a id="PostGame_SetContinueButtonRegistered"></a>
### PostGame_SetContinueButtonRegistered

```
void PostGame_SetContinueButtonRegistered( bool isRegistered )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_postgame.nut`

<a id="PostGame_ToggleVisibilityContinueButton"></a>
### PostGame_ToggleVisibilityContinueButton

```
void PostGame_ToggleVisibilityContinueButton( bool isVisible )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_postgame.nut`

<a id="PostGameFlow"></a>
### PostGameFlow

```
void PostGameFlow(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_lobby.nut`

<a id="PostGameGeneral_CanNavigateBack"></a>
### PostGameGeneral_CanNavigateBack

```
bool PostGameGeneral_CanNavigateBack(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_postgame_general.nut`

<a id="PostGameGeneral_OnContinue_Activate"></a>
### PostGameGeneral_OnContinue_Activate

```
void PostGameGeneral_OnContinue_Activate( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_postgame.nut`

<a id="PostGameGeneral_SetDisableNavigateBack"></a>
### PostGameGeneral_SetDisableNavigateBack

```
void PostGameGeneral_SetDisableNavigateBack( bool disableNavigateBack )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_postgame_general.nut`

<a id="PostGameGeneral_SetSkippableWait"></a>
### PostGameGeneral_SetSkippableWait

```
void PostGameGeneral_SetSkippableWait( bool skippableWaitSkipped = false )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_postgame_general.nut`

<a id="PrelaunchValidateAndLaunch"></a>
### PrelaunchValidateAndLaunch

```
void PrelaunchValidateAndLaunch(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_mainmenu.nut`

<a id="PrintMenuStack"></a>
### PrintMenuStack

```
void PrintMenuStack(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="PrintPartyData"></a>
### PrintPartyData

```
void PrintPartyData(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_utility.gnut`

<a id="PRIVATE_MATCH_TEAM_BUTTON_PANEL"></a>
### PRIVATE_MATCH_TEAM_BUTTON_PANEL

```
const string PRIVATE_MATCH_TEAM_BUTTON_PANEL = " "
```
- kind script; VM CLIENT, UI; family ui; const; source `scripts/vscripts/ui/panel_private_match_team_rosters.nut`

<a id="PRIVATE_MATCH_TEAM_FRAME_PANEL"></a>
### PRIVATE_MATCH_TEAM_FRAME_PANEL

```
const string PRIVATE_MATCH_TEAM_FRAME_PANEL = " "
```
- kind script; VM CLIENT, UI; family ui; const; source `scripts/vscripts/ui/panel_private_match_team_rosters.nut`

<a id="PRIVATE_MATCH_TEAM_HEADER_PANEL"></a>
### PRIVATE_MATCH_TEAM_HEADER_PANEL

```
const string PRIVATE_MATCH_TEAM_HEADER_PANEL = " "
```
- kind script; VM CLIENT, UI; family ui; const; source `scripts/vscripts/ui/panel_private_match_team_rosters.nut`

<a id="PrivateMatch_CycleAdminChatMode"></a>
### PrivateMatch_CycleAdminChatMode

```
void PrivateMatch_CycleAdminChatMode(  )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/menu_gamestatus_private_match.nut`

<a id="PrivateMatch_GameStatus_GetPlayerButton"></a>
### PrivateMatch_GameStatus_GetPlayerButton

```
var PrivateMatch_GameStatus_GetPlayerButton( entity player )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/menu_gamestatus_private_match.nut`

<a id="PrivateMatch_KickSelectedPlayer"></a>
### PrivateMatch_KickSelectedPlayer

```
void PrivateMatch_KickSelectedPlayer(  )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/panel_private_match_team_rosters.nut`

<a id="PrivateMatch_PopulateGameStatusMenu"></a>
### PrivateMatch_PopulateGameStatusMenu

```
void PrivateMatch_PopulateGameStatusMenu( var menu )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/menu_gamestatus_private_match.nut`

<a id="PrivateMatch_PopulateSpectCharSelectMenu"></a>
### PrivateMatch_PopulateSpectCharSelectMenu

```
void PrivateMatch_PopulateSpectCharSelectMenu( var menu )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/menu_private_match_spec_char_select.nut`

<a id="PrivateMatch_SpectCharSelect_ConfigurePlayerButton"></a>
### PrivateMatch_SpectCharSelect_ConfigurePlayerButton

```
void PrivateMatch_SpectCharSelect_ConfigurePlayerButton( var button, entity player )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/menu_private_match_spec_char_select.nut`

<a id="PrivateMatch_SquadEliminated"></a>
### PrivateMatch_SquadEliminated

```
void PrivateMatch_SquadEliminated( int teamIdx, int placement )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/menu_gamestatus_private_match.nut`

<a id="PrivateMatch_TeamRosters_Update"></a>
### PrivateMatch_TeamRosters_Update

```
void PrivateMatch_TeamRosters_Update( table< int, array< entity > > teamPlayersMap )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/panel_private_match_team_rosters.nut`

<a id="PrivateMatch_ToggleAdminSpectatorChat"></a>
### PrivateMatch_ToggleAdminSpectatorChat

```
void PrivateMatch_ToggleAdminSpectatorChat(  )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/menu_gamestatus_private_match.nut`

<a id="PrivateMatch_ToggleUpdatePlayerConnections"></a>
### PrivateMatch_ToggleUpdatePlayerConnections

```
void PrivateMatch_ToggleUpdatePlayerConnections( bool isActive )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/menu_gamestatus_private_match.nut`

<a id="PrivateMatch_UpdateChatTarget"></a>
### PrivateMatch_UpdateChatTarget

```
void PrivateMatch_UpdateChatTarget(  )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/menu_gamestatus_private_match.nut`

<a id="PrivateMatchMapSelect_IsEnabled"></a>
### PrivateMatchMapSelect_IsEnabled

```
bool PrivateMatchMapSelect_IsEnabled(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/private_match_map_select.nut`

<a id="PrivateMatchSpectCharSelectMenu_HideScoreboard"></a>
### PrivateMatchSpectCharSelectMenu_HideScoreboard

```
void PrivateMatchSpectCharSelectMenu_HideScoreboard(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_private_match_spec_char_select.nut`

<a id="PromoDialog_CanShow"></a>
### PromoDialog_CanShow

```
bool PromoDialog_CanShow(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/promoUM.nut`

<a id="PromoDialog_GetAllGifts"></a>
### PromoDialog_GetAllGifts

```
array<GRXContainerInfo> PromoDialog_GetAllGifts(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/promoUM.nut`

<a id="PromoDialog_InitPages"></a>
### PromoDialog_InitPages

```
void PromoDialog_InitPages(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/promoUM.nut`

<a id="PromoDialog_IsViewingDialog"></a>
### PromoDialog_IsViewingDialog

```
bool PromoDialog_IsViewingDialog(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/promoUM.nut`

<a id="PromoDialog_OpenHijackedUM"></a>
### PromoDialog_OpenHijackedUM

```
void PromoDialog_OpenHijackedUM( string titleText, string descText, string imageName )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/promoUM.nut`

<a id="PromoDialog_OpenToPage"></a>
### PromoDialog_OpenToPage

```
void PromoDialog_OpenToPage( int pageIndex )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/promoUM.nut`

<a id="PromoDialog_RemoveFromCache"></a>
### PromoDialog_RemoveFromCache

```
void PromoDialog_RemoveFromCache( int viewedGifts )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/promoUM.nut`

<a id="PromoDialog_UpdateBattlepassPromo"></a>
### PromoDialog_UpdateBattlepassPromo

```
void PromoDialog_UpdateBattlepassPromo( bool val )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/promoUM.nut`

<a id="PROTO_ShouldInventoryFooterHack"></a>
### PROTO_ShouldInventoryFooterHack

```
bool PROTO_ShouldInventoryFooterHack(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_survival_inventory.nut`

<a id="PROTO_Survival_DoInventoryMenusUseCommands"></a>
### PROTO_Survival_DoInventoryMenusUseCommands

```
bool PROTO_Survival_DoInventoryMenusUseCommands(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_survival_inventory.nut`

<a id="PulsateElem"></a>
### PulsateElem

```
void PulsateElem( var menu, var element, int startAlpha = 255, int endAlpha = 50, float rate = 1.0 )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menu_utility.nut`

<a id="PURCHASE_SUCCESS_SOUND"></a>
### PURCHASE_SUCCESS_SOUND

```
const string PURCHASE_SUCCESS_SOUND = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/_menus.nut`

<a id="PurchaseDialog"></a>
### PurchaseDialog

```
void PurchaseDialog( PurchaseDialogConfig cfg )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/confirm_purchase.nut`

<a id="QuipPanel_SetItemTypeFilter"></a>
### QuipPanel_SetItemTypeFilter

```
void QuipPanel_SetItemTypeFilter( array<int> filters )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_equippable_quips_v2.nut`

<a id="QuipsPanel_Update"></a>
### QuipsPanel_Update

```
void QuipsPanel_Update( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_equippable_quips_v2.nut`

<a id="RangeCustomizationMenu"></a>
### RangeCustomizationMenu

```
void RangeCustomizationMenu(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_system.nut`

<a id="RankedInfo_IsTabVisible"></a>
### RankedInfo_IsTabVisible

```
bool RankedInfo_IsTabVisible( string tabName )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_ranked_info.nut`

<a id="RankedInfo_SetInitialTab"></a>
### RankedInfo_SetInitialTab

```
void RankedInfo_SetInitialTab( string tabName )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_ranked_info.nut`

<a id="RankUpAnimation"></a>
### RankUpAnimation

```
void RankUpAnimation( var menu, int numRanksEarned, int scoreStart, int ladderPosition, int finalScore, bool isProvisionalGraduation = false )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_post_game_ranked.nut`

<a id="ReaderRui"></a>
### ReaderRui

```
struct ReaderRui
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/menu_comic_reader.nut`

```
var rui
int panelIndex = -1
bool isTransitioningOut = false
```

<a id="ReadyButtonActivate"></a>
### ReadyButtonActivate

```
void ReadyButtonActivate(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="ReadyShortcut_OnActivate"></a>
### ReadyShortcut_OnActivate

```
bool ReadyShortcut_OnActivate( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="RefreshButtonBinds"></a>
### RefreshButtonBinds

```
void RefreshButtonBinds( int presetIndex = -1 )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_gamepad_layout.nut`

<a id="RefreshTabsGRXData"></a>
### RefreshTabsGRXData

```
void RefreshTabsGRXData( TabData tabData )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="RefreshTabsSeasonalData"></a>
### RefreshTabsSeasonalData

```
void RefreshTabsSeasonalData(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_season_style.gnut`

<a id="RegisterButtonForUID"></a>
### RegisterButtonForUID

```
void RegisterButtonForUID( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_squad.nut`

<a id="RegisterMenuVarBool"></a>
### RegisterMenuVarBool

```
void RegisterMenuVarBool( string varName, bool value )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="RegisterMenuVarInt"></a>
### RegisterMenuVarInt

```
void RegisterMenuVarInt( string varName, int value )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="RegisterMenuVarVar"></a>
### RegisterMenuVarVar

```
void RegisterMenuVarVar( string varName, var value )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="RegisterTabNavigationInput"></a>
### RegisterTabNavigationInput

```
void RegisterTabNavigationInput(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="RegisterUIVarChangeCallback"></a>
### RegisterUIVarChangeCallback

```
void RegisterUIVarChangeCallback( string varName, callbackFunc )
```
- kind script; VM SERVER, UI; family ui; source `scripts/vscripts/ui/ui_vars.gnut`

<a id="RegisterWalletButtonPressCallbacks"></a>
### RegisterWalletButtonPressCallbacks

```
void RegisterWalletButtonPressCallbacks(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_store.nut`

<a id="RemoveCallback_LobbyPlaylist_OnSelectedPlaylistChanged"></a>
### RemoveCallback_LobbyPlaylist_OnSelectedPlaylistChanged

```
void RemoveCallback_LobbyPlaylist_OnSelectedPlaylistChanged( void functionref( string ) callbackFunc )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_lobby_playlist_utility.nut`

<a id="RemoveCallback_OnCustomMatchGameModeChanged"></a>
### RemoveCallback_OnCustomMatchGameModeChanged

```
void RemoveCallback_OnCustomMatchGameModeChanged( void functionref( CustomMatchCategory ) callbackFunc )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

<a id="RemoveCallback_OnCustomMatchLobbyDataChanged"></a>
### RemoveCallback_OnCustomMatchLobbyDataChanged

```
void RemoveCallback_OnCustomMatchLobbyDataChanged( void functionref( CustomMatch_LobbyState ) callbackFunc )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

<a id="RemoveCallback_OnCustomMatchPlayerDataChanged"></a>
### RemoveCallback_OnCustomMatchPlayerDataChanged

```
void RemoveCallback_OnCustomMatchPlayerDataChanged( void functionref( CustomMatch_LobbyPlayer ) callbackFunc )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

<a id="RemoveCallback_OnCustomMatchPlaylistsUpdated"></a>
### RemoveCallback_OnCustomMatchPlaylistsUpdated

```
void RemoveCallback_OnCustomMatchPlaylistsUpdated( void functionref( array<CustomMatchCategory> ) callbackFunc )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

<a id="RemoveCallback_OnCustomMatchSettingChanged"></a>
### RemoveCallback_OnCustomMatchSettingChanged

```
void RemoveCallback_OnCustomMatchSettingChanged( string setting, void functionref( string, string ) callbackFunc )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

<a id="RemoveCallback_OnCustomMatchStatsPushed"></a>
### RemoveCallback_OnCustomMatchStatsPushed

```
void RemoveCallback_OnCustomMatchStatsPushed( void functionref( int, CustomMatch_MatchSummary ) callbackFunc )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

<a id="RemoveCallback_OnPartyMemberAdded"></a>
### RemoveCallback_OnPartyMemberAdded

```
void RemoveCallback_OnPartyMemberAdded( void functionref() callbackFunc )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="RemoveCallback_OnPartyMemberRemoved"></a>
### RemoveCallback_OnPartyMemberRemoved

```
void RemoveCallback_OnPartyMemberRemoved( void functionref() callbackFunc )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="RemoveCallback_OnProgressionTrayClosed"></a>
### RemoveCallback_OnProgressionTrayClosed

```
void RemoveCallback_OnProgressionTrayClosed( void functionref() callbackFunc )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/progression_tray.nut`

<a id="RemoveCallback_OnProgressionTrayOpened"></a>
### RemoveCallback_OnProgressionTrayOpened

```
void RemoveCallback_OnProgressionTrayOpened( void functionref() callbackFunc )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/progression_tray.nut`

<a id="RemoveCallback_OnSeasonalDataUpdated"></a>
### RemoveCallback_OnSeasonalDataUpdated

```
void RemoveCallback_OnSeasonalDataUpdated( void functionref() callbackFunc )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_season_style.gnut`

<a id="RemoveCallback_OnTabChanged"></a>
### RemoveCallback_OnTabChanged

```
void RemoveCallback_OnTabChanged( void functionref() callbackFunc )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="RemoveCallback_OnTabWillChange"></a>
### RemoveCallback_OnTabWillChange

```
void RemoveCallback_OnTabWillChange( void functionref( TabData tabData, int tabIndex ) callbackFunc )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="RemoveCallback_OnTopLevelCustomizeContextChanged"></a>
### RemoveCallback_OnTopLevelCustomizeContextChanged

```
void RemoveCallback_OnTopLevelCustomizeContextChanged( var panel, void functionref( var ) callbackFunc )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="RemoveCallback_UserInfoUpdated"></a>
### RemoveCallback_UserInfoUpdated

```
void RemoveCallback_UserInfoUpdated( void functionref( string, string ) callbackFunc )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="RemoveEventHandlerFromButtonClass"></a>
### RemoveEventHandlerFromButtonClass

```
void RemoveEventHandlerFromButtonClass( var menu, string classname, int event, void functionref( var ) func )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="RemoveUICallback_InputModeChanged"></a>
### RemoveUICallback_InputModeChanged

```
void RemoveUICallback_InputModeChanged( void functionref( bool ) callbackFunc )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_vscript.gnut`

<a id="RemoveUICallback_LevelShutdown"></a>
### RemoveUICallback_LevelShutdown

```
void RemoveUICallback_LevelShutdown( void functionref() callback )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="RemoveUICallback_OnResolutionChanged"></a>
### RemoveUICallback_OnResolutionChanged

```
void RemoveUICallback_OnResolutionChanged( void functionref() callbackFunc )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="RepeatLastDevCommand"></a>
### RepeatLastDevCommand

```
void RepeatLastDevCommand( var _ )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_dev.nut`

<a id="RequestDownloadedImagePakLoad"></a>
### RequestDownloadedImagePakLoad

```
void RequestDownloadedImagePakLoad( string rpakName, int pakType, var imageElem = null, asset imageRef = $"" )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/image_pak_load.nut`

<a id="RestoreADSAdvancedDefaultsGamePad"></a>
### RestoreADSAdvancedDefaultsGamePad

```
void RestoreADSAdvancedDefaultsGamePad(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_controls_ads_advanced_console.nut`

<a id="RestoreADSDefaultsGamePad"></a>
### RestoreADSDefaultsGamePad

```
void RestoreADSDefaultsGamePad(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_controls_ads_console.nut`

<a id="RestoreADSDefaultsNX2"></a>
### RestoreADSDefaultsNX2

```
void RestoreADSDefaultsNX2(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_controls_ads_nx2.nut`

<a id="RestoreADSDefaultsPC"></a>
### RestoreADSDefaultsPC

```
void RestoreADSDefaultsPC(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_controls_ads_pc.nut`

<a id="RestoreADSMotionDefaultsGamePad"></a>
### RestoreADSMotionDefaultsGamePad

```
void RestoreADSMotionDefaultsGamePad(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_controls_ads_motion.nut`

<a id="RestoreGamepadDefaults"></a>
### RestoreGamepadDefaults

```
void RestoreGamepadDefaults(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_controls_gamepad.nut`

<a id="RestoreHUDDefaults"></a>
### RestoreHUDDefaults

```
void RestoreHUDDefaults(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_hud_options.nut`

<a id="RestoreLookControlsDefaults"></a>
### RestoreLookControlsDefaults

```
void RestoreLookControlsDefaults(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_controls_advanced_look.nut`

<a id="RestoreMouseKeyboardDefaults"></a>
### RestoreMouseKeyboardDefaults

```
void RestoreMouseKeyboardDefaults(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_controls_pc.nut`

<a id="RestoreSoundDefaults"></a>
### RestoreSoundDefaults

```
void RestoreSoundDefaults(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_sound.nut`

<a id="RestoreVideoDefaults"></a>
### RestoreVideoDefaults

```
void RestoreVideoDefaults(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_video.nut`

<a id="ResumeAndShowVideos"></a>
### ResumeAndShowVideos

```
void ResumeAndShowVideos( int videoPanelContext )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_utility.gnut`

<a id="ReturnToInbox"></a>
### ReturnToInbox

```
void ReturnToInbox(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/promoUM.nut`

<a id="RevertVideoSettings"></a>
### RevertVideoSettings

```
void RevertVideoSettings(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_video.nut`

<a id="RewardGroup"></a>
### RewardGroup

```
struct RewardGroup
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

```
int level
array<BattlePassReward> rewards
```

<a id="RewardPurchaseDialog"></a>
### RewardPurchaseDialog

```
void RewardPurchaseDialog( RewardPurchaseDialogConfig rpdcfg )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/reward_purchase_dialog.nut`

<a id="RewardPurchaseDialogConfig"></a>
### RewardPurchaseDialogConfig

```
struct RewardPurchaseDialogConfig
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/reward_purchase_dialog.nut`

```
int functionref() maxPurchasableLevelsCallback = null
int functionref() startingPurchaseLevelIdxCallback = null
bool functionref( int ) secondaryButtonAvailabilityCallback = null
string functionref( int ) purchaseButtonTextCallback = null
string functionref( int ) secondaryPurchaseButtonTextCallback = null
string functionref( int ) secondaryPurchaseButtonDescTextCallback = null
ItemFlavor functionref() getPurchaseFlavCallback = null
ItemFlavor functionref() getSecondaryPurchaseFlavCallback = null
array<string> functionref( int ) eliteBattlePassDescTextCallback = null
ToolTipData toolTipDataMaxPurchase
ToolTipData toolTipDataSecondaryButton
array<BattlePassReward> functionref( int, int ) rewardsCallback = null
int levelIndexStart
int startQuantity
bool secondaryButtonIsEnabled
string buttonLinkerText
string quantityText
string headerText
string titleText
string descText
string secondaryButtonUnavailableText
string quantityTextPlural
string titleTextPlural
string descTextPlural
bool eliteBatllePassOptionIsEnabled
string eliteBattlePassText
```

<a id="RHud_SetText"></a>
### RHud_SetText

```
void RHud_SetText( var element, string text )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menu_utility.nut`

<a id="RIGHT"></a>
### RIGHT

```
const int RIGHT = 1
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/ui_vscript.gnut`

<a id="Route_AddVGUIButtonNavigationEdge"></a>
### Route_AddVGUIButtonNavigationEdge

```
void Route_AddVGUIButtonNavigationEdge( var button, string destinationUrl = "", string actionName = "", bool functionref() isAvailableFunc = null )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="ROUTE_ARG_PAGE"></a>
### ROUTE_ARG_PAGE

```
const string ROUTE_ARG_PAGE = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="ROUTE_ARG_PAGINATION"></a>
### ROUTE_ARG_PAGINATION

```
const string ROUTE_ARG_PAGINATION = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="ROUTE_ARG_REFERRER"></a>
### ROUTE_ARG_REFERRER

```
const string ROUTE_ARG_REFERRER = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_Args_GetIndexedArgumentIndices"></a>
### Route_Args_GetIndexedArgumentIndices

```
array<int> Route_Args_GetIndexedArgumentIndices( table args, string baseKey )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_Args_GetIndexedArgumentKey"></a>
### Route_Args_GetIndexedArgumentKey

```
string Route_Args_GetIndexedArgumentKey( table args, string baseKey, int index )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_Args_GetIntResult"></a>
### Route_Args_GetIntResult

```
RouteArgIntResult Route_Args_GetIntResult( table args, string key, int defaultValue )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_Args_GetString"></a>
### Route_Args_GetString

```
string Route_Args_GetString( table args, string key, string defaultValue )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_Args_Has"></a>
### Route_Args_Has

```
bool Route_Args_Has( table args, string key )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_Args_HasIndexedArgumentCollision"></a>
### Route_Args_HasIndexedArgumentCollision

```
bool Route_Args_HasIndexedArgumentCollision( table args, string baseKey )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="ROUTE_BACK_BEHAVIOR_HIERARCHY"></a>
### ROUTE_BACK_BEHAVIOR_HIERARCHY

```
const string ROUTE_BACK_BEHAVIOR_HIERARCHY = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="ROUTE_BACK_BEHAVIOR_HISTORY"></a>
### ROUTE_BACK_BEHAVIOR_HISTORY

```
const string ROUTE_BACK_BEHAVIOR_HISTORY = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_BeginHistoryBack"></a>
### Route_BeginHistoryBack

```
bool Route_BeginHistoryBack( string url )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_BeginHistoryForward"></a>
### Route_BeginHistoryForward

```
bool Route_BeginHistoryForward( string url )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_ClearNavigationHistory"></a>
### Route_ClearNavigationHistory

```
void Route_ClearNavigationHistory(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_ClearOverlayPresentationRoute"></a>
### Route_ClearOverlayPresentationRoute

```
void Route_ClearOverlayPresentationRoute( var overlay = null )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_CompleteHistoryBack"></a>
### Route_CompleteHistoryBack

```
void Route_CompleteHistoryBack( string url, bool success )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_CompleteHistoryForward"></a>
### Route_CompleteHistoryForward

```
void Route_CompleteHistoryForward( string url, bool success )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_CreateNavigationEdgeOwner"></a>
### Route_CreateNavigationEdgeOwner

```
string Route_CreateNavigationEdgeOwner( string ownerKind )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="ROUTE_DIALOG_SUBTYPE_NONE"></a>
### ROUTE_DIALOG_SUBTYPE_NONE

```
const int ROUTE_DIALOG_SUBTYPE_NONE = 0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="ROUTE_DIALOG_SUBTYPE_POPUP"></a>
### ROUTE_DIALOG_SUBTYPE_POPUP

```
const int ROUTE_DIALOG_SUBTYPE_POPUP = 2
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="ROUTE_DIALOG_SUBTYPE_STANDARD"></a>
### ROUTE_DIALOG_SUBTYPE_STANDARD

```
const int ROUTE_DIALOG_SUBTYPE_STANDARD = 1
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_EvaluatePrecondition"></a>
### Route_EvaluatePrecondition

```
RoutePreconditionResult Route_EvaluatePrecondition( string url, string path, table typedArgs )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="ROUTE_EXTERNAL_FAILURE_DUPLICATE_ARGUMENT"></a>
### ROUTE_EXTERNAL_FAILURE_DUPLICATE_ARGUMENT

```
const string ROUTE_EXTERNAL_FAILURE_DUPLICATE_ARGUMENT = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="ROUTE_EXTERNAL_FAILURE_INVALID_ARGUMENT"></a>
### ROUTE_EXTERNAL_FAILURE_INVALID_ARGUMENT

```
const string ROUTE_EXTERNAL_FAILURE_INVALID_ARGUMENT = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="ROUTE_EXTERNAL_FAILURE_INVALID_URL"></a>
### ROUTE_EXTERNAL_FAILURE_INVALID_URL

```
const string ROUTE_EXTERNAL_FAILURE_INVALID_URL = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="ROUTE_EXTERNAL_FAILURE_MALFORMED_ESCAPE"></a>
### ROUTE_EXTERNAL_FAILURE_MALFORMED_ESCAPE

```
const string ROUTE_EXTERNAL_FAILURE_MALFORMED_ESCAPE = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="ROUTE_EXTERNAL_FAILURE_MISSING_REQUIRED_ARGUMENT"></a>
### ROUTE_EXTERNAL_FAILURE_MISSING_REQUIRED_ARGUMENT

```
const string ROUTE_EXTERNAL_FAILURE_MISSING_REQUIRED_ARGUMENT = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="ROUTE_EXTERNAL_FAILURE_RESERVED_ARGUMENT"></a>
### ROUTE_EXTERNAL_FAILURE_RESERVED_ARGUMENT

```
const string ROUTE_EXTERNAL_FAILURE_RESERVED_ARGUMENT = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="ROUTE_EXTERNAL_FAILURE_UNKNOWN_ARGUMENT"></a>
### ROUTE_EXTERNAL_FAILURE_UNKNOWN_ARGUMENT

```
const string ROUTE_EXTERNAL_FAILURE_UNKNOWN_ARGUMENT = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="ROUTE_EXTERNAL_FAILURE_UNKNOWN_CONTRACT"></a>
### ROUTE_EXTERNAL_FAILURE_UNKNOWN_CONTRACT

```
const string ROUTE_EXTERNAL_FAILURE_UNKNOWN_CONTRACT = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_FindShorthandRoute"></a>
### Route_FindShorthandRoute

```
RouteShorthandLookupResult Route_FindShorthandRoute( string shorthandId )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_GetContract"></a>
### Route_GetContract

```
RouteContractDef Route_GetContract( string url = "" )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_GetDeclaredRoutePaths"></a>
### Route_GetDeclaredRoutePaths

```
array<string> Route_GetDeclaredRoutePaths(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_GetEdgesForRoute"></a>
### Route_GetEdgesForRoute

```
array<RouteNavigationEdgeDef> Route_GetEdgesForRoute( string route = "" )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_GetHistoryBackUrl"></a>
### Route_GetHistoryBackUrl

```
string Route_GetHistoryBackUrl(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_GetHistoryForwardUrl"></a>
### Route_GetHistoryForwardUrl

```
string Route_GetHistoryForwardUrl(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_GetNavigationEdgeRuntimeState"></a>
### Route_GetNavigationEdgeRuntimeState

```
RouteNavigationEdgeRuntimeState Route_GetNavigationEdgeRuntimeState( RouteNavigationEdgeDef edge )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_GetNavigationSourceUrlForRTKPanel"></a>
### Route_GetNavigationSourceUrlForRTKPanel

```
string Route_GetNavigationSourceUrlForRTKPanel( rtk_panel panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_GetRouteUrlForElement"></a>
### Route_GetRouteUrlForElement

```
string Route_GetRouteUrlForElement( var element )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_GetUrlQueryParams"></a>
### Route_GetUrlQueryParams

```
table Route_GetUrlQueryParams( string url )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_Init"></a>
### Route_Init

```
void Route_Init(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_IsHistoryTraversalPending"></a>
### Route_IsHistoryTraversalPending

```
bool Route_IsHistoryTraversalPending(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_IsKnownRoute"></a>
### Route_IsKnownRoute

```
bool Route_IsKnownRoute( string url )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_IsNavigationSourceForActiveMenu"></a>
### Route_IsNavigationSourceForActiveMenu

```
bool Route_IsNavigationSourceForActiveMenu( string sourceUrl )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="ROUTE_METADATA_BACK_BEHAVIOR"></a>
### ROUTE_METADATA_BACK_BEHAVIOR

```
const string ROUTE_METADATA_BACK_BEHAVIOR = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_OnActiveMenuClosed"></a>
### Route_OnActiveMenuClosed

```
void Route_OnActiveMenuClosed( var currentActiveMenu, var nextActiveMenu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_OnHidePanelInternal"></a>
### Route_OnHidePanelInternal

```
void Route_OnHidePanelInternal( var hiddenPanel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_OnMenuAdvanced"></a>
### Route_OnMenuAdvanced

```
void Route_OnMenuAdvanced( var newMenu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_OnShowPanelInternal"></a>
### Route_OnShowPanelInternal

```
void Route_OnShowPanelInternal( var shownPanel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_PreconditionAllowed"></a>
### Route_PreconditionAllowed

```
RoutePreconditionResult Route_PreconditionAllowed(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_PreconditionBlocked"></a>
### Route_PreconditionBlocked

```
RoutePreconditionResult Route_PreconditionBlocked( string reasonCode = "", string fallbackUrl = "" )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_PreconditionPending"></a>
### Route_PreconditionPending

```
RoutePreconditionResult Route_PreconditionPending( string reasonCode = "", string fallbackUrl = "" )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="ROUTE_PRESENTATION_DIALOG"></a>
### ROUTE_PRESENTATION_DIALOG

```
const int ROUTE_PRESENTATION_DIALOG = 1
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="ROUTE_PRESENTATION_OVERLAY"></a>
### ROUTE_PRESENTATION_OVERLAY

```
const int ROUTE_PRESENTATION_OVERLAY = 2
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="ROUTE_PRESENTATION_PRIMARY"></a>
### ROUTE_PRESENTATION_PRIMARY

```
const int ROUTE_PRESENTATION_PRIMARY = 0
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_RebuildOwnedMenuRouteContract"></a>
### Route_RebuildOwnedMenuRouteContract

```
void Route_RebuildOwnedMenuRouteContract( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_RebuildOwnedPanelRouteContract"></a>
### Route_RebuildOwnedPanelRouteContract

```
void Route_RebuildOwnedPanelRouteContract( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_RegisterDialogMenuContract"></a>
### Route_RegisterDialogMenuContract

```
void Route_RegisterDialogMenuContract( var menu, bool isPopup )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_RegisterInputNavigationBinding"></a>
### Route_RegisterInputNavigationBinding

```
void Route_RegisterInputNavigationBinding( string ownerName, int input, string destinationUrl = "", void functionref( var ) callback = null, bool functionref() isAvailableFunc = null, string actionKind = " ", string actionName = "", table<string, string> metadata = {} )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_RegisterNavigationEdgeForElement"></a>
### Route_RegisterNavigationEdgeForElement

```
int Route_RegisterNavigationEdgeForElement( var element, string registrationOwner, RouteNavigationEdgeDef edge )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_RegisterNavigationEdgeForOwner"></a>
### Route_RegisterNavigationEdgeForOwner

```
int Route_RegisterNavigationEdgeForOwner( string registrationOwner, RouteNavigationEdgeDef edge )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_RegisterOverlayMenuContract"></a>
### Route_RegisterOverlayMenuContract

```
void Route_RegisterOverlayMenuContract( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_RegisterOwnedRouteContractForMenu"></a>
### Route_RegisterOwnedRouteContractForMenu

```
void Route_RegisterOwnedRouteContractForMenu( var menu, RouteContractDef contract, void functionref( string scope, string url, string path, table args ) callback = null )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_RegisterOwnedRouteContractForPanel"></a>
### Route_RegisterOwnedRouteContractForPanel

```
void Route_RegisterOwnedRouteContractForPanel( var panel, RouteContractDef contract, void functionref( string scope, string url, string path, table args ) callback = null )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_RemoveNavigationEdgesForOwner"></a>
### Route_RemoveNavigationEdgesForOwner

```
void Route_RemoveNavigationEdgesForOwner( string registrationOwner )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_ReportCurrentMenuRoute"></a>
### Route_ReportCurrentMenuRoute

```
void Route_ReportCurrentMenuRoute( var menu, string fallbackUrl, string decoration )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_ReportCurrentRoute"></a>
### Route_ReportCurrentRoute

```
void Route_ReportCurrentRoute( string url, bool unreliable = false, string decoration = "", bool refineCurrentHistoryEntry = false )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_ReportTargetPage"></a>
### Route_ReportTargetPage

```
void Route_ReportTargetPage( int page, rtk_behavior paginationBehavior )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_ReportTargetRoute"></a>
### Route_ReportTargetRoute

```
void Route_ReportTargetRoute( string url )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_SetCurrentPage"></a>
### Route_SetCurrentPage

```
void Route_SetCurrentPage( int page, rtk_behavior paginationBehavior, bool unreliable = false, string decoration = "" )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_SetOverlayPresentationRoute"></a>
### Route_SetOverlayPresentationRoute

```
void Route_SetOverlayPresentationRoute( var overlay, bool ownsForegroundInput = false )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_SetTargetRouteSilently"></a>
### Route_SetTargetRouteSilently

```
void Route_SetTargetRouteSilently( string url )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_TableToQueryString"></a>
### Route_TableToQueryString

```
string Route_TableToQueryString( table args = {} )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="Route_TryValidateExternalUrl"></a>
### Route_TryValidateExternalUrl

```
RouteExternalUrlValidationResult Route_TryValidateExternalUrl( string url )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_broker.gnut`

<a id="RouteArgIntResult"></a>
### RouteArgIntResult

```
struct RouteArgIntResult
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/ui_route_broker.gnut`

```
int value = 0
bool isValid = false
bool wasPresent = false
```

<a id="RouteContractDef"></a>
### RouteContractDef

```
struct RouteContractDef
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/ui_route_broker.gnut`

```
string prefix = ""
string ownerName = ""
string description = ""
string exclusivityGroup = ""
string overlayGroup = ""
int presentationKind = ROUTE_PRESENTATION_PRIMARY
int dialogSubtype = ROUTE_DIALOG_SUBTYPE_NONE
bool sendTelemetry = true
array<RouteManifestArgSpec> args = []
array<RouteManifestChildSpec> staticChildren = []
array<string> exampleUrls = []
array<string> reasonCodes = []
table<string, string> metadata = {}
bool functionref() isAvailableFunc = null
RoutePreconditionResult functionref( string, string, table ) preconditionFunc = null
array<table> functionref() dynamicChildEnumerator = null
```

<a id="RouteExternalUrlValidationResult"></a>
### RouteExternalUrlValidationResult

```
struct RouteExternalUrlValidationResult
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/ui_route_broker.gnut`

```
bool success = false
string url = ""
string path = ""
string failureReason = ""
table args = {}
int contractIndex = -1
```

<a id="RouteManifestArgSpec"></a>
### RouteManifestArgSpec

```
struct RouteManifestArgSpec
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/ui_route_broker.gnut`

```
string name = ""
string type = ""
string description = ""
bool required = false
array<string> exampleValues = []
array<string> allowedValues = []
```

<a id="RouteManifestChildSpec"></a>
### RouteManifestChildSpec

```
struct RouteManifestChildSpec
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/ui_route_broker.gnut`

```
string pathSuffix = ""
string description = ""
bool dynamic = false
```

<a id="RouteNavigationEdgeDef"></a>
### RouteNavigationEdgeDef

```
struct RouteNavigationEdgeDef
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/ui_route_broker.gnut`

```
bool routeNavigationEdge = false
bool sendTelemetry = false
string sourceUrl = ""
string sourcePrefix = ""
string destinationUrl = ""
string destinationIdentity = ""
string ownerName = ""
string actionKind = ""
string actionName = ""
string label = ""
string description = ""
int input = -1
table<string, string> metadata = {}
bool functionref() isAvailableFunc = null
string functionref() destinationUrlFunc = null
RoutePreconditionResult functionref() preconditionFunc = null
```

<a id="RouteNavigationEdgeRuntimeState"></a>
### RouteNavigationEdgeRuntimeState

```
struct RouteNavigationEdgeRuntimeState
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/ui_route_broker.gnut`

```
string destinationUrl = ""
string resolutionState = ""
string availabilityState = ""
string reasonCode = ""
string fallbackUrl = ""
bool availableByFunction = true
bool currentlyAvailable = true
bool normalNavigable = false
bool forceNavigable = false
```

<a id="RoutePreconditionResult"></a>
### RoutePreconditionResult

```
struct RoutePreconditionResult
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/ui_route_broker.gnut`

```
bool allowed = true
bool blocked = false
bool pending = false
string reasonCode = ""
string fallbackUrl = ""
```

<a id="RouteShorthandLookupResult"></a>
### RouteShorthandLookupResult

```
struct RouteShorthandLookupResult
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/ui_route_broker.gnut`

```
bool found = false
bool ambiguous = false
string path = ""
```

<a id="RouteStateData"></a>
### RouteStateData

```
struct RouteStateData
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/ui_route_broker.gnut`

```
string targetRoute = ""
string currentRoute = ""
string currentRouteTrust = " "
string currentRouteSource = ""
string currentPrimaryPresentationRoute = ""
string currentOverlayPresentationRoute = ""
int targetRouteSerial = 0
int currentRouteSerial = 0
int nextRouteSubscriptionId = 1
int authoritativeNavigationTargetSerial = 0
array<RouteSubscriptionDef> routeSubscriptions = []
array<RouteContractDef> routeContracts = []
array<string> currentDialogPresentationRoutes = []
table<string, table<string, bool> > routeContractOwnerArgNames = {}
table<string, table<string, bool> > routeContractOwnerMetadataKeys = {}
table<string, table<string, bool> > routeContractOwnerScalarFields = {}
table<string, string> shorthandRoutes = {}
bool unhandledNavInProgress = false
```

<a id="RouteSubscriptionDef"></a>
### RouteSubscriptionDef

```
struct RouteSubscriptionDef
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/ui_route_broker.gnut`

```
int id = 0
string prefix = ""
string ownerName = ""
bool watchTarget = true
bool watchCurrent = true
bool isOwner = false
void functionref( string scope, string url, string path, table args ) callback = null
```

<a id="RTK_APEX_PACKS_PANEL"></a>
### RTK_APEX_PACKS_PANEL

```
const string RTK_APEX_PACKS_PANEL = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_panel_store.nut`

<a id="RTKFeatureTutorialDialog_OnDestroy"></a>
### RTKFeatureTutorialDialog_OnDestroy

```
void RTKFeatureTutorialDialog_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/feature_tutorial.nut`

<a id="RTKFeatureTutorialDialog_OnInitialize"></a>
### RTKFeatureTutorialDialog_OnInitialize

```
void RTKFeatureTutorialDialog_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/feature_tutorial.nut`

<a id="RTKFeatureTutorialDialog_Properties"></a>
### RTKFeatureTutorialDialog_Properties

```
struct RTKFeatureTutorialDialog_Properties
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/dialogs/feature_tutorial.nut`

```
rtk_panel footers
```

<a id="RTKLobbyModelStruct"></a>
### RTKLobbyModelStruct

```
struct RTKLobbyModelStruct
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/menu_lobby.nut`

```
int inGameFriendCount
string inGameFriendLocKey
```

<a id="RTKPlayLTMAboutModelStruct"></a>
### RTKPlayLTMAboutModelStruct

```
struct RTKPlayLTMAboutModelStruct
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/lobby_panel_play.nut`

```
bool visible = false
bool hasSplashArt = false
bool hovered = false
bool extendBorder = false
bool isController = false
string buttonText = ""
asset emblemImage = $""
vector emblemColor = < 1, 1, 1 >
float emblemAlpha = 1.0
string titleText = ""
string descText = ""
string modeName = ""
string splashTitleText = ""
bool bigSplashTitleText = false
vector modeColor = < 0.6796, 0.004, 0.004 >
asset splashArtInnerAssetPath = $""
asset splashArtOuterAssetPath = $""
int endTime = -1
string comingSoonName = ""
int comingSoonTime = -1
```

<a id="RTKPlayMenuModelStruct"></a>
### RTKPlayMenuModelStruct

```
struct RTKPlayMenuModelStruct
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/lobby_panel_play.nut`

```
RTKPlayLTMAboutModelStruct& aboutMode
RTKPlayMenuTakeoverModelStruct& aboutModeTimer
RTKPlayMenuTakeoverModelStruct& takeoverSlot1
RTKPlayMenuTakeoverModelStruct& takeoverSlot2
array<RTKLobbySquadStatusButtonModel> squadButtons
bool showFillSquad
bool enableFillSquad
bool fillSquad
```

<a id="RTKPlayMenuTakeoverModelStruct"></a>
### RTKPlayMenuTakeoverModelStruct

```
struct RTKPlayMenuTakeoverModelStruct
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/lobby_panel_play.nut`

```
int endTime = 0
```

<a id="RTKProgresionTrayButton_UpdateBindPath"></a>
### RTKProgresionTrayButton_UpdateBindPath

```
void RTKProgresionTrayButton_UpdateBindPath( int pageIndex = 0 )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/rtk_progression_tray_button_controller.nut`

<a id="RTKProgressionTray_OnInitialize"></a>
### RTKProgressionTray_OnInitialize

```
void RTKProgressionTray_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/progression_tray.nut`

<a id="RTKProgressionTray_OnPreDestroy"></a>
### RTKProgressionTray_OnPreDestroy

```
void RTKProgressionTray_OnPreDestroy( rtk_behavior self )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/progression_tray.nut`

<a id="RTKProgressionTray_Properties"></a>
### RTKProgressionTray_Properties

```
struct RTKProgressionTray_Properties
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/progression_tray.nut`

```
rtk_panel paginationNav
rtk_behavior deepLinkButton0
rtk_behavior deepLinkButton1
```

<a id="RTKProgressionTray_UpdateModel"></a>
### RTKProgressionTray_UpdateModel

```
void RTKProgressionTray_UpdateModel(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/progression_tray.nut`

<a id="RTKProgressionTrayButton_GetBattlePassBadgeDataModel"></a>
### RTKProgressionTrayButton_GetBattlePassBadgeDataModel

```
RTKBadgeModel RTKProgressionTrayButton_GetBattlePassBadgeDataModel(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/rtk_progression_tray_button_controller.nut`

<a id="RTKProgressionTrayButton_GetNextPassRewardDataModel"></a>
### RTKProgressionTrayButton_GetNextPassRewardDataModel

```
RTKBattlepassTrackItemStruct RTKProgressionTrayButton_GetNextPassRewardDataModel( int passType, ItemFlavor ornull pass = null )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/rtk_progression_tray_button_controller.nut`

<a id="RTKProgressionTrayButton_InitMetaData"></a>
### RTKProgressionTrayButton_InitMetaData

```
void RTKProgressionTrayButton_InitMetaData( string behaviorType, string structType )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/rtk_progression_tray_button_controller.nut`

<a id="RTKProgressionTrayButton_OnInitialize"></a>
### RTKProgressionTrayButton_OnInitialize

```
void RTKProgressionTrayButton_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/rtk_progression_tray_button_controller.nut`

<a id="RTKProgressionTrayButton_OnPreDestroy"></a>
### RTKProgressionTrayButton_OnPreDestroy

```
void RTKProgressionTrayButton_OnPreDestroy( rtk_behavior self )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/rtk_progression_tray_button_controller.nut`

<a id="RTKProgressionTrayButton_Properties"></a>
### RTKProgressionTrayButton_Properties

```
struct RTKProgressionTrayButton_Properties
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/rtk_progression_tray_button_controller.nut`

```
rtk_behavior buttonBehavior
string genericPanelFullPath
string pathToPage
```

<a id="RTKProgressionTrayButtonModel"></a>
### RTKProgressionTrayButtonModel

```
struct RTKProgressionTrayButtonModel
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/rtk_progression_tray_button_controller.nut`

```
RTKBadgeModel& badgeLeft
asset rewardIconLeft
string rewardStringLeft
RTKBattlepassTrackItemStruct& rewardRight
RTKBadgeModel& badgeRight
asset rewardIconRight
int rewardQuantityRight
int mythicTierRight = -1
int currentProgress
int maxProgress
```

<a id="RTKProgressionTrayDeepLinkButtons"></a>
### RTKProgressionTrayDeepLinkButtons

```
struct RTKProgressionTrayDeepLinkButtons
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/progression_tray.nut`

```
string linkType
string link
string label
```

<a id="RTKProgressionTrayHeaderData"></a>
### RTKProgressionTrayHeaderData

```
struct RTKProgressionTrayHeaderData
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/progression_tray.nut`

```
string categoryTitle
string sectionTitle
string sectionDescription
string goalText
vector categoryBackgroundColor
asset sectionBackground
vector progressBarBGColor
vector progressBarFillColor
int currentProgress
int maxProgress
asset customCenterImage
asset rewardIcon
int rewardQuantity
int mythicTier = -1
RTKBattlepassTrackItemStruct& passReward
asset badgeIcon
RTKBadgeModel& badgeReward
bool hasMythicFrame = false
```

<a id="RTKProgressionTrayModel"></a>
### RTKProgressionTrayModel

```
struct RTKProgressionTrayModel
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/progression_tray.nut`

```
array<RTKProgressionTrayPage> pages
int pageIndex
bool isOpen
array<RTKChallengesPaginationPip> navPipArray
int trackedCount
```

<a id="RTKProgressionTrayPage"></a>
### RTKProgressionTrayPage

```
struct RTKProgressionTrayPage
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/progression_tray.nut`

```
RTKProgressionTrayHeaderData& header
array<RTKChallengeItemModel> challenges
RTKProgressionTrayButtonModel& trayButton
int endDate
array<RTKProgressionTrayDeepLinkButtons> deeplinkButtons
int category
int tileID = -1
bool hasBoost
bool isBRMode
bool isNBRMode
```

<a id="RTKProgressTrayButton_GetItemAssetHeight"></a>
### RTKProgressTrayButton_GetItemAssetHeight

```
int RTKProgressTrayButton_GetItemAssetHeight( ItemFlavor flav )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/rtk_progression_tray_button_controller.nut`

<a id="RTKProgressTrayButton_GetItemAssetWidth"></a>
### RTKProgressTrayButton_GetItemAssetWidth

```
int RTKProgressTrayButton_GetItemAssetWidth( ItemFlavor flav )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/rtk_progression_tray_button_controller.nut`

<a id="RTKProgressTrayButton_GetLatestPage"></a>
### RTKProgressTrayButton_GetLatestPage

```
int RTKProgressTrayButton_GetLatestPage(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/rtk_progression_tray_button_controller.nut`

<a id="RTKProgressTrayButton_SetLatestPage"></a>
### RTKProgressTrayButton_SetLatestPage

```
void RTKProgressTrayButton_SetLatestPage( int page )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/rtk_progression_tray_button_controller.nut`

<a id="RTKRewardCeremonyAnimation_OnDestroy"></a>
### RTKRewardCeremonyAnimation_OnDestroy

```
void RTKRewardCeremonyAnimation_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/rtk_reward_ceremony_animation_controller.nut`

<a id="RTKRewardCeremonyAnimation_OnInitialize"></a>
### RTKRewardCeremonyAnimation_OnInitialize

```
void RTKRewardCeremonyAnimation_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/rtk_reward_ceremony_animation_controller.nut`

<a id="RTKRewardCeremonyAnimation_Properties"></a>
### RTKRewardCeremonyAnimation_Properties

```
struct RTKRewardCeremonyAnimation_Properties
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/rtk_reward_ceremony_animation_controller.nut`

<a id="RuiSetArg"></a>
### RuiSetArg

```
void RuiSetArg( var rui, string argName, var argVal )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_utility.gnut`

<a id="RuiSetArgByType"></a>
### RuiSetArgByType

```
void RuiSetArgByType( var rui, string argName, var argVal, int ruiArgType )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_utility.gnut`

<a id="RuiSetArgIfExistsByType"></a>
### RuiSetArgIfExistsByType

```
void RuiSetArgIfExistsByType( var rui, string argName, var argVal, int ruiArgType )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_utility.gnut`

<a id="RunCodeDevCommandByAlias"></a>
### RunCodeDevCommandByAlias

```
void RunCodeDevCommandByAlias( string alias )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_dev.nut`

<a id="SaveSettingsConVars"></a>
### SaveSettingsConVars

```
void SaveSettingsConVars( array<ConVarData> savedConVarData )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_settings.nut`

<a id="SCBUI_PlayerConnectedOrDisconnected"></a>
### SCBUI_PlayerConnectedOrDisconnected

```
void SCBUI_PlayerConnectedOrDisconnected( bool joinSound )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_dialog.nut`

<a id="ScoreboardMenu_CustomMatch_GetButtonTeamID"></a>
### ScoreboardMenu_CustomMatch_GetButtonTeamID

```
int ScoreboardMenu_CustomMatch_GetButtonTeamID( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_teams_scoreboard.nut`

<a id="ScoreboardMenu_CustomMatch_GetHeaderForButton"></a>
### ScoreboardMenu_CustomMatch_GetHeaderForButton

```
var ScoreboardMenu_CustomMatch_GetHeaderForButton( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_teams_scoreboard.nut`

<a id="ScoreboardMenu_IsTryingToViewProfileOfPlayerInScoreboard"></a>
### ScoreboardMenu_IsTryingToViewProfileOfPlayerInScoreboard

```
bool ScoreboardMenu_IsTryingToViewProfileOfPlayerInScoreboard(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_teams_scoreboard.nut`

<a id="ScoreboardMenu_SetHighlightTeamFrame"></a>
### ScoreboardMenu_SetHighlightTeamFrame

```
void ScoreboardMenu_SetHighlightTeamFrame( int teamIndex, vector teamColor )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_teams_scoreboard.nut`

<a id="ScriptCallback_UnlockAchievement"></a>
### ScriptCallback_UnlockAchievement

```
void ScriptCallback_UnlockAchievement( int achievementID )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_utility.gnut`

<a id="ScrollPanel_InitPanel"></a>
### ScrollPanel_InitPanel

```
void ScrollPanel_InitPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_scroll_panel.gnut`

<a id="ScrollPanel_InitScrollBar"></a>
### ScrollPanel_InitScrollBar

```
void ScrollPanel_InitScrollBar( var panel, var scrollBarElement, bool addEventHandler = true, bool cursorMustBeOver = false )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_scroll_panel.gnut`

<a id="ScrollPanel_Refresh"></a>
### ScrollPanel_Refresh

```
void ScrollPanel_Refresh( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_scroll_panel.gnut`

<a id="ScrollPanel_ScrollIntoView"></a>
### ScrollPanel_ScrollIntoView

```
void ScrollPanel_ScrollIntoView( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_scroll_panel.gnut`

<a id="ScrollPanel_SetActive"></a>
### ScrollPanel_SetActive

```
void ScrollPanel_SetActive( var panel, bool state )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_scroll_panel.gnut`

<a id="ScrollPanel_UpdateHeightFromElement"></a>
### ScrollPanel_UpdateHeightFromElement

```
void ScrollPanel_UpdateHeightFromElement( var contentPanel, string elementName )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_scroll_panel.gnut`

<a id="ScrollPanelInit"></a>
### ScrollPanelInit

```
void ScrollPanelInit(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_scroll_panel.gnut`

<a id="sDownloadedImageAsset"></a>
### sDownloadedImageAsset

```
struct sDownloadedImageAsset
```
- kind script; VM CLIENT, UI; family ui; struct; source `scripts/vscripts/ui/image_pak_load.nut`

```
asset image
bool isFallback
```

<a id="Season_GetColor"></a>
### Season_GetColor

```
vector Season_GetColor( ItemFlavor event )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="Season_GetHeaderTextColor"></a>
### Season_GetHeaderTextColor

```
vector Season_GetHeaderTextColor( ItemFlavor event )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="Season_GetLobbyBannerLeftImage"></a>
### Season_GetLobbyBannerLeftImage

```
asset Season_GetLobbyBannerLeftImage( ItemFlavor season )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="Season_GetLobbyBannerLeftImageCapstone"></a>
### Season_GetLobbyBannerLeftImageCapstone

```
asset Season_GetLobbyBannerLeftImageCapstone( ItemFlavor season )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="Season_GetLobbyBannerRightImage"></a>
### Season_GetLobbyBannerRightImage

```
asset Season_GetLobbyBannerRightImage( ItemFlavor season )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="Season_GetLobbyBannerRightImageCapstone"></a>
### Season_GetLobbyBannerRightImageCapstone

```
asset Season_GetLobbyBannerRightImageCapstone( ItemFlavor season )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="Season_GetLobbyLogoCaptsoneOffset"></a>
### Season_GetLobbyLogoCaptsoneOffset

```
vector Season_GetLobbyLogoCaptsoneOffset( ItemFlavor season )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="Season_GetLobbyLogoCaptsoneScale"></a>
### Season_GetLobbyLogoCaptsoneScale

```
float Season_GetLobbyLogoCaptsoneScale( ItemFlavor season )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="Season_GetLongName"></a>
### Season_GetLongName

```
string Season_GetLongName( ItemFlavor season )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="Season_GetNewColor"></a>
### Season_GetNewColor

```
vector Season_GetNewColor( ItemFlavor event )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="Season_GetShortName"></a>
### Season_GetShortName

```
string Season_GetShortName( ItemFlavor season )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="Season_GetSmallLogo"></a>
### Season_GetSmallLogo

```
asset Season_GetSmallLogo( ItemFlavor season )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="Season_GetSmallLogoBg"></a>
### Season_GetSmallLogoBg

```
asset Season_GetSmallLogoBg( ItemFlavor season )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="Season_GetSubTabBarFocusedCol"></a>
### Season_GetSubTabBarFocusedCol

```
vector Season_GetSubTabBarFocusedCol( ItemFlavor event )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="Season_GetSubTabBarSelectedCol"></a>
### Season_GetSubTabBarSelectedCol

```
vector Season_GetSubTabBarSelectedCol( ItemFlavor event )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="Season_GetSubTabBGFocusedCol"></a>
### Season_GetSubTabBGFocusedCol

```
vector Season_GetSubTabBGFocusedCol( ItemFlavor event )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="Season_GetSubTabBGSelectedCol"></a>
### Season_GetSubTabBGSelectedCol

```
vector Season_GetSubTabBGSelectedCol( ItemFlavor event )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="Season_GetSubTabGlowFocusedCol"></a>
### Season_GetSubTabGlowFocusedCol

```
vector Season_GetSubTabGlowFocusedCol( ItemFlavor event )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="Season_GetSubTabTextDefaultCol"></a>
### Season_GetSubTabTextDefaultCol

```
vector Season_GetSubTabTextDefaultCol( ItemFlavor event )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="Season_GetSubTabTextFocusedCol"></a>
### Season_GetSubTabTextFocusedCol

```
vector Season_GetSubTabTextFocusedCol( ItemFlavor event )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="Season_GetSubTabTextSelectedCol"></a>
### Season_GetSubTabTextSelectedCol

```
vector Season_GetSubTabTextSelectedCol( ItemFlavor event )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="Season_GetTabBarFocusedCol"></a>
### Season_GetTabBarFocusedCol

```
vector Season_GetTabBarFocusedCol( ItemFlavor event )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="Season_GetTabBarSelectedCol"></a>
### Season_GetTabBarSelectedCol

```
vector Season_GetTabBarSelectedCol( ItemFlavor event )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="Season_GetTabBGFocusedCol"></a>
### Season_GetTabBGFocusedCol

```
vector Season_GetTabBGFocusedCol( ItemFlavor event )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="Season_GetTabBGSelectedCol"></a>
### Season_GetTabBGSelectedCol

```
vector Season_GetTabBGSelectedCol( ItemFlavor event )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="Season_GetTabGlowFocusedCol"></a>
### Season_GetTabGlowFocusedCol

```
vector Season_GetTabGlowFocusedCol( ItemFlavor event )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="Season_GetTabTextDefaultCol"></a>
### Season_GetTabTextDefaultCol

```
vector Season_GetTabTextDefaultCol( ItemFlavor event )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="Season_GetTabTextFocusedCol"></a>
### Season_GetTabTextFocusedCol

```
vector Season_GetTabTextFocusedCol( ItemFlavor event )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="Season_GetTabTextSelectedCol"></a>
### Season_GetTabTextSelectedCol

```
vector Season_GetTabTextSelectedCol( ItemFlavor event )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="Season_GetTimeRemainingText"></a>
### Season_GetTimeRemainingText

```
string Season_GetTimeRemainingText( ItemFlavor season )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="Season_GetTimeRemainingTextColor"></a>
### Season_GetTimeRemainingTextColor

```
vector Season_GetTimeRemainingTextColor( ItemFlavor event )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="Season_GetTitleTextColor"></a>
### Season_GetTitleTextColor

```
vector Season_GetTitleTextColor( ItemFlavor event )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="SeasonPanel_GetLastMenuNavDirectionTopLevel"></a>
### SeasonPanel_GetLastMenuNavDirectionTopLevel

```
bool SeasonPanel_GetLastMenuNavDirectionTopLevel(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_season.nut`

<a id="SeasonStyleData"></a>
### SeasonStyleData

```
struct SeasonStyleData
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/_season_style.gnut`

```
bool hasRefreshedOnce = false
asset seasonBannerLeftCapstone = $""
asset seasonBannerLeftImage = $""
asset seasonBannerLogo = $""
asset seasonBannerLogoBg = $""
asset seasonBannerRightImage = $""
asset seasonBannerRightCaptsone = $""
vector seasonLogoCapstoneOffset = <0.0, 0.0, 0.0>
float seasonLogoCapstoneScale = 1.0
vector titleTextColor = <1.0, 1.0, 1.0>
vector headerTextColor = <1.0, 1.0, 1.0>
vector seasonColor = <1.0, 1.0, 1.0>
vector seasonNewColor = <1.0, 1.0, 1.0>
vector tabDefaultTextCol = <1.0, 1.0, 1.0>
vector tabFocusedTextCol = <1.0, 1.0, 1.0>
vector tabSelectedTextCol = <1.0, 1.0, 1.0>
vector tabFocusedBGCol = <1.0, 1.0, 1.0>
vector tabSelectedBGCol = <1.0, 1.0, 1.0>
vector tabFocusedBarCol = <1.0, 1.0, 1.0>
vector tabSelectedBarCol = <1.0, 1.0, 1.0>
vector tabGlowFocusedCol = <1.0, 1.0, 1.0>
vector subtabDefaultTextCol = <1.0, 1.0, 1.0>
vector subtabFocusedTextCol = <1.0, 1.0, 1.0>
vector subtabSelectedTextCol = <1.0, 1.0, 1.0>
vector subtabFocusedBGCol = <1.0, 1.0, 1.0>
vector subtabSelectedBGCol = <1.0, 1.0, 1.0>
vector subtabFocusedBarCol = <1.0, 1.0, 1.0>
vector subtabSelectedBarCol = <1.0, 1.0, 1.0>
vector subtabGlowFocusedCol = <1.0, 1.0, 1.0>
```

<a id="SelectOptic_CancelButton_Activate"></a>
### SelectOptic_CancelButton_Activate

```
void SelectOptic_CancelButton_Activate( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/arenas_select_optic.nut`

<a id="SelectSlot_CancelButton_Activate"></a>
### SelectSlot_CancelButton_Activate

```
void SelectSlot_CancelButton_Activate( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/select_slot.nut`

<a id="SelectSlot_Common_AdjustButtons"></a>
### SelectSlot_Common_AdjustButtons

```
void SelectSlot_Common_AdjustButtons( var panel, array<var> buttonList, var displayItem, var swapIcon )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/select_slot.nut`

<a id="SelectSlot_GetCharacter"></a>
### SelectSlot_GetCharacter

```
ItemFlavor ornull SelectSlot_GetCharacter(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/select_slot.nut`

<a id="SelectSlot_GetCursorPos"></a>
### SelectSlot_GetCursorPos

```
vector SelectSlot_GetCursorPos(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/select_slot.nut`

<a id="SelectSlot_GetEquipFunc"></a>
### SelectSlot_GetEquipFunc

```
void functionref( int ) SelectSlot_GetEquipFunc( int )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/select_slot.nut`

<a id="SelectSlot_GetItem"></a>
### SelectSlot_GetItem

```
ItemFlavor SelectSlot_GetItem(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/select_slot.nut`

<a id="SelectSlot_GetLoadoutEntries"></a>
### SelectSlot_GetLoadoutEntries

```
array< LoadoutEntry > SelectSlot_GetLoadoutEntries(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/select_slot.nut`

<a id="SendOpenInvite"></a>
### SendOpenInvite

```
void SendOpenInvite( bool state )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_matchmaking_utility.nut`

<a id="SendPINSettingsEvent"></a>
### SendPINSettingsEvent

```
void SendPINSettingsEvent(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_settings.nut`

<a id="ServerBrowser_EnsureMainMenu"></a>
### ServerBrowser_EnsureMainMenu

```
void ServerBrowser_EnsureMainMenu(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_serverbrowser.nut`

<a id="ServerBrowserShared_Bind"></a>
### ServerBrowserShared_Bind

```
void ServerBrowserShared_Bind( var panel, var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/serverbrowser_shared.nut`

<a id="ServerBrowserShared_CancelModJoin"></a>
### ServerBrowserShared_CancelModJoin

```
void ServerBrowserShared_CancelModJoin(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/serverbrowser_shared.nut`

<a id="ServerBrowserShared_IsBound"></a>
### ServerBrowserShared_IsBound

```
bool ServerBrowserShared_IsBound(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/serverbrowser_shared.nut`

<a id="ServerBrowserShared_IsModJoinBusy"></a>
### ServerBrowserShared_IsModJoinBusy

```
bool ServerBrowserShared_IsModJoinBusy(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/serverbrowser_shared.nut`

<a id="ServerBrowserShared_JoinEntry"></a>
### ServerBrowserShared_JoinEntry

```
void ServerBrowserShared_JoinEntry( int index )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/serverbrowser_shared.nut`
- One join entry for both server browsers: checks, approval for missing mods, password, connect.

<a id="ServerBrowserShared_OnClearFilters"></a>
### ServerBrowserShared_OnClearFilters

```
void ServerBrowserShared_OnClearFilters( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/serverbrowser_shared.nut`

<a id="ServerBrowserShared_OnConnect"></a>
### ServerBrowserShared_OnConnect

```
void ServerBrowserShared_OnConnect( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/serverbrowser_shared.nut`

<a id="ServerBrowserShared_OnHide"></a>
### ServerBrowserShared_OnHide

```
void ServerBrowserShared_OnHide(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/serverbrowser_shared.nut`

<a id="ServerBrowserShared_OnPageDown"></a>
### ServerBrowserShared_OnPageDown

```
void ServerBrowserShared_OnPageDown( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/serverbrowser_shared.nut`

<a id="ServerBrowserShared_OnPageUp"></a>
### ServerBrowserShared_OnPageUp

```
void ServerBrowserShared_OnPageUp( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/serverbrowser_shared.nut`

<a id="ServerBrowserShared_OnRefresh"></a>
### ServerBrowserShared_OnRefresh

```
void ServerBrowserShared_OnRefresh( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/serverbrowser_shared.nut`

<a id="ServerBrowserShared_OnRowClick"></a>
### ServerBrowserShared_OnRowClick

```
void ServerBrowserShared_OnRowClick( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/serverbrowser_shared.nut`

<a id="ServerBrowserShared_OnSearchChanged"></a>
### ServerBrowserShared_OnSearchChanged

```
void ServerBrowserShared_OnSearchChanged( var entry )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/serverbrowser_shared.nut`

<a id="ServerBrowserShared_OnShow"></a>
### ServerBrowserShared_OnShow

```
void ServerBrowserShared_OnShow(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/serverbrowser_shared.nut`

<a id="ServerBrowserShared_PendingJoinNote"></a>
### ServerBrowserShared_PendingJoinNote

```
string ServerBrowserShared_PendingJoinNote(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/serverbrowser_shared.nut`

<a id="ServerBrowserShared_Unbind"></a>
### ServerBrowserShared_Unbind

```
void ServerBrowserShared_Unbind(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/serverbrowser_shared.nut`

<a id="ServerBrowserShared_WatchPendingJoin"></a>
### ServerBrowserShared_WatchPendingJoin

```
void ServerBrowserShared_WatchPendingJoin(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/serverbrowser_shared.nut`
- Runs from UI start; ends once there is nothing saved or the player was asked.

<a id="ServerBrowserShared_WireControls"></a>
### ServerBrowserShared_WireControls

```
void ServerBrowserShared_WireControls( var panel, var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/serverbrowser_shared.nut`

<a id="ServerCallback_GamemodeSelectorInitialize"></a>
### ServerCallback_GamemodeSelectorInitialize

```
void ServerCallback_GamemodeSelectorInitialize(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="ServerCallback_GotBPFromPremier"></a>
### ServerCallback_GotBPFromPremier

```
void ServerCallback_GotBPFromPremier(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="ServerCallback_OpenDevMenu"></a>
### ServerCallback_OpenDevMenu

```
void ServerCallback_OpenDevMenu(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_dev.nut`

<a id="ServerCallback_OpenSurvivalExitMenu"></a>
### ServerCallback_OpenSurvivalExitMenu

```
void ServerCallback_OpenSurvivalExitMenu( bool showSummary )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_survival_exit.nut`

<a id="ServerCallback_PrivateMatch_OnEntityKilled"></a>
### ServerCallback_PrivateMatch_OnEntityKilled

```
void ServerCallback_PrivateMatch_OnEntityKilled( entity attacker, entity victim )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/menu_gamestatus_private_match.nut`

<a id="ServerCallback_SetPlaylistById"></a>
### ServerCallback_SetPlaylistById

```
void ServerCallback_SetPlaylistById( int playlistId )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="ServerToClient_UpdateItem"></a>
### ServerToClient_UpdateItem

```
void ServerToClient_UpdateItem( entity lootEnt )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/survival_ground_list.nut`

<a id="SetActiveLobbyPopup"></a>
### SetActiveLobbyPopup

```
void SetActiveLobbyPopup( LobbyPopup popup )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_lobby.nut`

<a id="SetAimTrainerChallengeInProgress"></a>
### SetAimTrainerChallengeInProgress

```
void SetAimTrainerChallengeInProgress( bool isInProgress )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_system.nut`

<a id="SetButtonRuiText"></a>
### SetButtonRuiText

```
void SetButtonRuiText( var elem, string text )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_utility.gnut`

<a id="SetCardPropertyIndex"></a>
### SetCardPropertyIndex

```
void SetCardPropertyIndex( int propertyIndex )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_character_banners_v2.nut`

<a id="SetCharacterSkillsPanelLegend"></a>
### SetCharacterSkillsPanelLegend

```
void SetCharacterSkillsPanelLegend( ItemFlavor character, bool showGladCard = false )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_character_abilities.nut`

<a id="SetChatModeButtonText"></a>
### SetChatModeButtonText

```
void SetChatModeButtonText( string newText )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_gamestatus_private_match.nut`

<a id="SetChatTargetText"></a>
### SetChatTargetText

```
void SetChatTargetText( string target )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_gamestatus_private_match.nut`

<a id="SetClearBlur"></a>
### SetClearBlur

```
void SetClearBlur( var menu, bool val )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="SetCollectionEventAboutPageEvent"></a>
### SetCollectionEventAboutPageEvent

```
void SetCollectionEventAboutPageEvent( ItemFlavor ornull event )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_collection_event_about.nut`

<a id="SetCustomizeConsumablesMenuDefaultTab"></a>
### SetCustomizeConsumablesMenuDefaultTab

```
void SetCustomizeConsumablesMenuDefaultTab( int index )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_customize_consumables.nut`

<a id="SetCustomizeMiscMenuDefaultTab"></a>
### SetCustomizeMiscMenuDefaultTab

```
void SetCustomizeMiscMenuDefaultTab( int index )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_misc_customize.nut`

<a id="SetCustomMatchShareToken"></a>
### SetCustomMatchShareToken

```
void SetCustomMatchShareToken( bool isAdmin )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_custom_match_token_share.nut`

<a id="SetDialog"></a>
### SetDialog

```
void SetDialog( var menu, bool val )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="SetDialogFlowDisabledState"></a>
### SetDialogFlowDisabledState

```
void SetDialogFlowDisabledState( bool disabled )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="SetDialogFlowPersistenceTables"></a>
### SetDialogFlowPersistenceTables

```
void SetDialogFlowPersistenceTables( string persistenceVar, var value = true )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="SetElementsTextByClassname"></a>
### SetElementsTextByClassname

```
void SetElementsTextByClassname( var menu, string className, string text )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menu_utility.nut`

<a id="SetFiringRangeChallengeInProgress"></a>
### SetFiringRangeChallengeInProgress

```
void SetFiringRangeChallengeInProgress( bool isInProgress )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_system.nut`

<a id="SetFooterPanelVisibility"></a>
### SetFooterPanelVisibility

```
void SetFooterPanelVisibility( var menu, bool visible )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="SetFooterText"></a>
### SetFooterText

```
void SetFooterText( var menu, int alignment, int index, string text )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_footer.nut`

<a id="SetGamepadCursorEnabled"></a>
### SetGamepadCursorEnabled

```
void SetGamepadCursorEnabled( var menu, bool val )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="SetImagesByClassname"></a>
### SetImagesByClassname

```
void SetImagesByClassname( var menu, string className, asset filename )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menu_utility.nut`

<a id="SetIsPromoImageHijacked"></a>
### SetIsPromoImageHijacked

```
void SetIsPromoImageHijacked( bool isHijacked )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/image_pak_load.nut`

<a id="SetIsSelfClosingMenu"></a>
### SetIsSelfClosingMenu

```
void SetIsSelfClosingMenu( var menu, bool val )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="SetLabelRuiText"></a>
### SetLabelRuiText

```
void SetLabelRuiText( var elem, string text )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_utility.gnut`

<a id="SetLaserSightOptionsMenuColor"></a>
### SetLaserSightOptionsMenuColor

```
void SetLaserSightOptionsMenuColor( vector color )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_laser_sight_options.nut`

<a id="SetLastLocalPingObjIDForUI"></a>
### SetLastLocalPingObjIDForUI

```
void SetLastLocalPingObjIDForUI( int lastLocalPingObjID )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_control_respawn_menu.nut`

<a id="SetLastMenuNavDirection"></a>
### SetLastMenuNavDirection

```
void SetLastMenuNavDirection( bool val )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="SetLaunchingState"></a>
### SetLaunchingState

```
void SetLaunchingState( int val )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_main.nut`

<a id="SetLaunchState"></a>
### SetLaunchState

```
void SetLaunchState( int launchState, string details = "", string prompt = "" )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_mainmenu.nut`

<a id="SetMenuVarBool"></a>
### SetMenuVarBool

```
void SetMenuVarBool( string varName, bool value )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="SetMenuVarInt"></a>
### SetMenuVarInt

```
void SetMenuVarInt( string varName, int value )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="SetMenuVarVar"></a>
### SetMenuVarVar

```
void SetMenuVarVar( string varName, var value )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="SetModeSelectMenuOpen"></a>
### SetModeSelectMenuOpen

```
void SetModeSelectMenuOpen( bool val )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="SetNamedRuiBool"></a>
### SetNamedRuiBool

```
void SetNamedRuiBool( var elem, string name, bool state )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_utility.gnut`

<a id="SetNamedRuiImage"></a>
### SetNamedRuiImage

```
void SetNamedRuiImage( var elem, string name, asset assetName )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_utility.gnut`

<a id="SetNamedRuiText"></a>
### SetNamedRuiText

```
void SetNamedRuiText( var elem, string name, string text )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_utility.gnut`

<a id="SetNav"></a>
### SetNav

```
void SetNav( array<var> buttons )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/clui_menus.nut`

<a id="SetNavUpDown"></a>
### SetNavUpDown

```
void SetNavUpDown( array< array<var> > buttons )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/clui_menus.nut`

<a id="SetNewsButtonTooltip"></a>
### SetNewsButtonTooltip

```
void SetNewsButtonTooltip( int status )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="SetOptIn"></a>
### SetOptIn

```
void SetOptIn( bool state )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_system.nut`

<a id="SetOverlay"></a>
### SetOverlay

```
void SetOverlay( var menu, bool val )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="SetPanelAlphaOverTime"></a>
### SetPanelAlphaOverTime

```
void SetPanelAlphaOverTime( var panel, int alpha, float duration )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menu_utility.nut`

<a id="SetPanelClearBlur"></a>
### SetPanelClearBlur

```
void SetPanelClearBlur( var panel, bool val )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="SetPanelDefaultFocus"></a>
### SetPanelDefaultFocus

```
void SetPanelDefaultFocus( var panel, var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="SetPanelInputHandler"></a>
### SetPanelInputHandler

```
void SetPanelInputHandler( var panel, int inputID, bool functionref( var panel ) func )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="SetPanelTabEnabled"></a>
### SetPanelTabEnabled

```
void SetPanelTabEnabled( var panel, bool enabled )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="SetPanelTabNew"></a>
### SetPanelTabNew

```
void SetPanelTabNew( var panel, bool new )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="SetPanelTabTitle"></a>
### SetPanelTabTitle

```
void SetPanelTabTitle( var panel, string title )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_utility.gnut`

<a id="SetPanelTabVisible"></a>
### SetPanelTabVisible

```
void SetPanelTabVisible( var panel, bool visible )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="SetPlayerTooltipAfterCallback"></a>
### SetPlayerTooltipAfterCallback

```
void SetPlayerTooltipAfterCallback( var button, bool isMatchAdminSpectator, bool viewProfileAllowed )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_teams_scoreboard.nut`

<a id="SetPopup"></a>
### SetPopup

```
void SetPopup( var menu, bool val )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="SetPurchaseDialogStatus"></a>
### SetPurchaseDialogStatus

```
void SetPurchaseDialogStatus( int status )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/confirm_purchase.nut`

<a id="SetRespawnOverlayIdleString"></a>
### SetRespawnOverlayIdleString

```
void SetRespawnOverlayIdleString( string message )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_respawn_overlay.nut`

<a id="SetRespawnOverlayString"></a>
### SetRespawnOverlayString

```
void SetRespawnOverlayString( string message )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_respawn_overlay.nut`

<a id="SetRespawnOverlayTime"></a>
### SetRespawnOverlayTime

```
void SetRespawnOverlayTime( float respawnStartTime, float respawnEndTime )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_respawn_overlay.nut`

<a id="SetShowingMap"></a>
### SetShowingMap

```
void SetShowingMap( bool val )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="SetSpawnButtonTooltipData"></a>
### SetSpawnButtonTooltipData

```
void SetSpawnButtonTooltipData( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_control_respawn_menu.nut`

<a id="SetSpecatorChatModeState"></a>
### SetSpecatorChatModeState

```
void SetSpecatorChatModeState( bool isActive, bool isSelected )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_gamestatus_private_match.nut`

<a id="SetTabBackground"></a>
### SetTabBackground

```
void SetTabBackground( TabData tabData, var background, int backgroundEnum )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="SetTabBaseWidth"></a>
### SetTabBaseWidth

```
void SetTabBaseWidth( TabDef tabDef, int width )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="SetTabDefEnabled"></a>
### SetTabDefEnabled

```
void SetTabDefEnabled( TabDef tabDef, bool state )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="SetTabDefsToSeasonal"></a>
### SetTabDefsToSeasonal

```
void SetTabDefsToSeasonal( TabData tabData )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="SetTabDefVisible"></a>
### SetTabDefVisible

```
void SetTabDefVisible( TabDef tabDef, bool state )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="SetTabLeftSound"></a>
### SetTabLeftSound

```
void SetTabLeftSound( var panel, string sound )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="SetTabNavigationCallback"></a>
### SetTabNavigationCallback

```
void SetTabNavigationCallback( TabData tabData, void functionref( TabDef ) callbackFunc )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="SetTabNavigationEnabled"></a>
### SetTabNavigationEnabled

```
void SetTabNavigationEnabled( var menu, bool state )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="SetTabNavigationEndCallback"></a>
### SetTabNavigationEndCallback

```
void SetTabNavigationEndCallback( TabData tabData, int tabSide, void functionref() callbackFunc )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="SetTabRightSound"></a>
### SetTabRightSound

```
void SetTabRightSound( var panel, string sound )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="SetTeamName_OnOnSave"></a>
### SetTeamName_OnOnSave

```
void SetTeamName_OnOnSave( int teamIndex, string newTeamName )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/panel_private_match_team_rosters.nut`

<a id="SetTextCountUp"></a>
### SetTextCountUp

```
void SetTextCountUp( var menu, var label, value, string tickAlias = "", float delay = 0.2, string formatString = "", float duration = 0.5, string locString = "", startValue = 0 )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menu_utility.nut`

<a id="Settings_GetDetailPanel"></a>
### Settings_GetDetailPanel

```
var Settings_GetDetailPanel( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_settings.nut`

<a id="SettingsButton_SetDescription"></a>
### SettingsButton_SetDescription

```
void SettingsButton_SetDescription( var button, string descText )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_settings.nut`

<a id="SettingsButton_SetDescriptionAndChildren"></a>
### SettingsButton_SetDescriptionAndChildren

```
void SettingsButton_SetDescriptionAndChildren( var button, string descText )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_settings.nut`

<a id="SettingsButton_SetShieldDescription"></a>
### SettingsButton_SetShieldDescription

```
void SettingsButton_SetShieldDescription( string descText )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_firing_range_settings_general.nut`

<a id="SettingsButtonConfig"></a>
### SettingsButtonConfig

```
struct SettingsButtonConfig
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/lobby_panel_settings.nut`

```
string title = ""
string description = ""
string note = ""
asset image = $""
bool additionalWidget = false
bool isOnlyLeader = false
```

<a id="SettingsMenu_OnActivate"></a>
### SettingsMenu_OnActivate

```
void SettingsMenu_OnActivate( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_system.nut`

<a id="SettingsPanel_GetDefaultImageForIndex"></a>
### SettingsPanel_GetDefaultImageForIndex

```
asset SettingsPanel_GetDefaultImageForIndex( int index )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_settings.nut`

<a id="SettingsPanel_NavigateToSavedSelection"></a>
### SettingsPanel_NavigateToSavedSelection

```
void SettingsPanel_NavigateToSavedSelection(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_settings.nut`

<a id="SettingsPanel_SetContentPanelHeight"></a>
### SettingsPanel_SetContentPanelHeight

```
void SettingsPanel_SetContentPanelHeight( var contentPanel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_settings.nut`

<a id="SetTopLevelCustomizeContext"></a>
### SetTopLevelCustomizeContext

```
void SetTopLevelCustomizeContext( ItemFlavor ornull item )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="SetUIVar"></a>
### SetUIVar

```
void SetUIVar( table<string,var> obj, string varName, value )
```
- kind script; VM SERVER; family ui; source `scripts/vscripts/ui/ui_vars.gnut`
- Hooked up in code to .ui

<a id="SetUpAccessToTheCurrenciesWallet"></a>
### SetUpAccessToTheCurrenciesWallet

```
void SetUpAccessToTheCurrenciesWallet(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/userinfo.nut`

<a id="SetupAlterLoadout"></a>
### SetupAlterLoadout

```
void SetupAlterLoadout(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_dev.nut`

<a id="SetupDevCommand"></a>
### SetupDevCommand

```
void SetupDevCommand( string label, string command, bool canBeUsedInMatchmaking = false )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_dev.nut`

<a id="SetupDevFunc"></a>
### SetupDevFunc

```
void SetupDevFunc( string label, void functionref( var ) func, var opParm = null )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_dev.nut`

<a id="SetupDevMenu"></a>
### SetupDevMenu

```
void SetupDevMenu( string label, void functionref( var ) func, var opParm = null )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_dev.nut`

<a id="SetupSettingsButton"></a>
### SetupSettingsButton

```
var SetupSettingsButton( var button, string buttonText, string description, asset image, bool showAdditional = false, bool isOnlyLeader = false )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_settings.nut`

<a id="SetupSettingsButtonConfig"></a>
### SetupSettingsButtonConfig

```
var SetupSettingsButtonConfig( var button, SettingsButtonConfig buttonConfig )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_settings.nut`

<a id="SetupSettingsSlider"></a>
### SetupSettingsSlider

```
array<var> SetupSettingsSlider( var slider, string buttonText, string description, asset image, bool showAdditional = false )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_settings.nut`

<a id="SetVideoCompleteFunc"></a>
### SetVideoCompleteFunc

```
void SetVideoCompleteFunc( void functionref() func )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_play_video.nut`

<a id="SetWaypointDataForUI"></a>
### SetWaypointDataForUI

```
void SetWaypointDataForUI( int waypointEHI, bool isVisible, int waypointTeamUsage, int waypointType, float xPos, float yPos, string tooltipNameInfo, float capturePercentage = 0.0, int currentControllingTeam = ALLIANCE_NONE, int currentOwner = ALLIANCE_NONE, int neutralPointOwnership = ALLIANCE_NONE, int localPlayerAlliance = ALLIANCE_NONE, bool hasEmphasis = false, int team0PlayersOnObj = 0, int team1PlayersOnObj = 0, int numTeamPings = 0 )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_control_respawn_menu.nut`

<a id="Sh_InitToolTips"></a>
### Sh_InitToolTips

```
void Sh_InitToolTips(  )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/sh_tooltips.nut`

<a id="Sh_InitWeaponStatUtility"></a>
### Sh_InitWeaponStatUtility

```
void Sh_InitWeaponStatUtility(  )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/sh_weapon_stat_utility.nut`

<a id="ShouldDisplayOptInOptions"></a>
### ShouldDisplayOptInOptions

```
bool ShouldDisplayOptInOptions(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_system.nut`

<a id="ShouldDisplayTallButton"></a>
### ShouldDisplayTallButton

```
bool ShouldDisplayTallButton( ItemFlavor flav )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="ShouldShowGiftDisclaimer"></a>
### ShouldShowGiftDisclaimer

```
bool ShouldShowGiftDisclaimer(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_store_inspect.nut`

<a id="ShouldShowLastGameRankedAbandonForgivenessDialog"></a>
### ShouldShowLastGameRankedAbandonForgivenessDialog

```
bool ShouldShowLastGameRankedAbandonForgivenessDialog(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="ShouldShowMatchmakingDelayDialog"></a>
### ShouldShowMatchmakingDelayDialog

```
bool ShouldShowMatchmakingDelayDialog(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="ShouldShowPremiumCurrencyDialog"></a>
### ShouldShowPremiumCurrencyDialog

```
bool ShouldShowPremiumCurrencyDialog( bool dialogFlow = false, bool resetCurrencyDialogShowed = false )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="ShowAnticheatReportDialog"></a>
### ShowAnticheatReportDialog

```
bool ShowAnticheatReportDialog(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="ShowElementsByClassname"></a>
### ShowElementsByClassname

```
void ShowElementsByClassname( var menu, string className )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menu_utility.nut`

<a id="ShowGiftCeremonyDialog"></a>
### ShowGiftCeremonyDialog

```
void ShowGiftCeremonyDialog( string headerText, string titleText, string descText, array<BattlePassReward> awards )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_reward_ceremony.nut`

<a id="ShowLastGameRankedAbandonForgivenessDialog"></a>
### ShowLastGameRankedAbandonForgivenessDialog

```
void ShowLastGameRankedAbandonForgivenessDialog(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="ShowMatchConnectDialog"></a>
### ShowMatchConnectDialog

```
void ShowMatchConnectDialog(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_dialog.nut`

<a id="ShowMatchmakingDelayDialog"></a>
### ShowMatchmakingDelayDialog

```
void ShowMatchmakingDelayDialog(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="ShowNotification"></a>
### ShowNotification

```
void ShowNotification(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/notifications.nut`

<a id="ShowPanel"></a>
### ShowPanel

```
void ShowPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="ShowPanelInternal"></a>
### ShowPanelInternal

```
void ShowPanelInternal( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="ShowPendingPurchaseDialog"></a>
### ShowPendingPurchaseDialog

```
void ShowPendingPurchaseDialog(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="ShowPremiumCurrencyDialog"></a>
### ShowPremiumCurrencyDialog

```
void ShowPremiumCurrencyDialog( bool dialogFlow )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="ShowRewardCeremonyAnimationDialog"></a>
### ShowRewardCeremonyAnimationDialog

```
void ShowRewardCeremonyAnimationDialog( ItemFlavor flav )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/rtk_reward_ceremony_animation_controller.nut`

<a id="ShowRewardCeremonyDialog"></a>
### ShowRewardCeremonyDialog

```
void ShowRewardCeremonyDialog( string headerText, string titleText, string descText, array<BattlePassReward> awards, bool isForBattlePass, bool isForQuest, bool noShowLow, bool playSound, bool isForRankedEvent )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_reward_ceremony.nut`

<a id="ShowScoreboardTransition"></a>
### ShowScoreboardTransition

```
void ShowScoreboardTransition( vector scoreboardMaxSize = < 1920, 1080, 0 >, vector offset = < 0, 0, 0 >, bool useBlur = true )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_scoreboard_transition.nut`

<a id="ShutdownAllPanels"></a>
### ShutdownAllPanels

```
void ShutdownAllPanels(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="sImagePakLoadRequest"></a>
### sImagePakLoadRequest

```
struct sImagePakLoadRequest
```
- kind script; VM CLIENT; family ui; struct; source `scripts/vscripts/ui/image_pak_load.nut`

```
var imageElem
asset imageRef
string rpakName
int pakType
```

<a id="SkinsPanel_CreateTabs"></a>
### SkinsPanel_CreateTabs

```
void SkinsPanel_CreateTabs(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_character_skins_v2.nut`

<a id="SkinsPanel_DestroyTabs"></a>
### SkinsPanel_DestroyTabs

```
void SkinsPanel_DestroyTabs(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_character_skins_v2.nut`

<a id="SnapbackFighterSelectMenu_AutoSelect"></a>
### SnapbackFighterSelectMenu_AutoSelect

```
void SnapbackFighterSelectMenu_AutoSelect( int assignedIndex )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_snapback_fighter_select.nut`

<a id="SnapbackFighterSelectMenu_Close"></a>
### SnapbackFighterSelectMenu_Close

```
void SnapbackFighterSelectMenu_Close(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_snapback_fighter_select.nut`

<a id="SnapbackFighterSelectMenu_Init"></a>
### SnapbackFighterSelectMenu_Init

```
void SnapbackFighterSelectMenu_Init( var newMenuArg )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_snapback_fighter_select.nut`

<a id="SnapbackFighterSelectMenu_IsOpen"></a>
### SnapbackFighterSelectMenu_IsOpen

```
bool SnapbackFighterSelectMenu_IsOpen(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_snapback_fighter_select.nut`

<a id="SnapbackFighterSelectMenu_Open"></a>
### SnapbackFighterSelectMenu_Open

```
void SnapbackFighterSelectMenu_Open( float selectEndTime )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_snapback_fighter_select.nut`

<a id="SnapbackFighterSelectMenu_SetLocalPlayerSlot"></a>
### SnapbackFighterSelectMenu_SetLocalPlayerSlot

```
void SnapbackFighterSelectMenu_SetLocalPlayerSlot( int playerSlotIndex )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_snapback_fighter_select.nut`

<a id="SnapbackFighterSelectMenu_SetSquadMuteState"></a>
### SnapbackFighterSelectMenu_SetSquadMuteState

```
void SnapbackFighterSelectMenu_SetSquadMuteState( int isMuted )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_snapback_fighter_select.nut`

<a id="SnapbackFighterSelectMenu_SetTeammatePortrait"></a>
### SnapbackFighterSelectMenu_SetTeammatePortrait

```
void SnapbackFighterSelectMenu_SetTeammatePortrait( int playerSlotIndex, asset portrait )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_snapback_fighter_select.nut`

<a id="SnapbackFighterSelectMenu_TeammateHover"></a>
### SnapbackFighterSelectMenu_TeammateHover

```
void SnapbackFighterSelectMenu_TeammateHover( int playerSlotIndex, int fighterIndex )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_snapback_fighter_select.nut`

<a id="SnapbackFighterSelectMenu_TeammatePicked"></a>
### SnapbackFighterSelectMenu_TeammatePicked

```
void SnapbackFighterSelectMenu_TeammatePicked( int playerSlotIndex, int fighterIndex )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_snapback_fighter_select.nut`

<a id="SocialButton_OnActivate"></a>
### SocialButton_OnActivate

```
void SocialButton_OnActivate( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="SocialEvent_RemoveActiveClubInvite"></a>
### SocialEvent_RemoveActiveClubInvite

```
void SocialEvent_RemoveActiveClubInvite( ClubHeader club )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/social_event_popup.nut`

<a id="SocialEventUpdate"></a>
### SocialEventUpdate

```
void SocialEventUpdate(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/social_event_popup.nut`

<a id="SocialPopup_GetPartyInviteReasonString"></a>
### SocialPopup_GetPartyInviteReasonString

```
string SocialPopup_GetPartyInviteReasonString( int eventReasonIdx )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/social_event_popup.nut`

<a id="SoundPanel_GetConVarData"></a>
### SoundPanel_GetConVarData

```
array<ConVarData> SoundPanel_GetConVarData(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_sound.nut`

<a id="SpeakerLine"></a>
### SpeakerLine

```
struct SpeakerLine
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/menu_lore_reader.nut`

```
bool enabled = false
string character
string textLine
asset portrait
```

<a id="SquadButton_OnActivate"></a>
### SquadButton_OnActivate

```
bool SquadButton_OnActivate( var button, int keyId, bool isDown, int scriptIDDefault = -1 )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="StartSearchForPartyServer"></a>
### StartSearchForPartyServer

```
void StartSearchForPartyServer(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_mainmenu.nut`

<a id="StopSearchForPartyServer"></a>
### StopSearchForPartyServer

```
void StopSearchForPartyServer( string details, string prompt )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_mainmenu.nut`

<a id="StopUISoundsInSequence"></a>
### StopUISoundsInSequence

```
void StopUISoundsInSequence( var handle )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_utility.gnut`

<a id="STORE_MYTHIC_SHOP"></a>
### STORE_MYTHIC_SHOP

```
const string STORE_MYTHIC_SHOP = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_panel_store.nut`

<a id="STORE_OFFER_SHOP"></a>
### STORE_OFFER_SHOP

```
const string STORE_OFFER_SHOP = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_panel_store.nut`

<a id="STORE_SET_ITEM_SHOP"></a>
### STORE_SET_ITEM_SHOP

```
const string STORE_SET_ITEM_SHOP = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_panel_store.nut`

<a id="STORE_SPECIAL_OFFERS"></a>
### STORE_SPECIAL_OFFERS

```
const string STORE_SPECIAL_OFFERS = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/lobby_panel_store.nut`

<a id="StoreInspectMenu_AttemptOpenWithOffer"></a>
### StoreInspectMenu_AttemptOpenWithOffer

```
void StoreInspectMenu_AttemptOpenWithOffer( GRXScriptOffer offer, bool isEventShopDialog = false )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_store_inspect.nut`

<a id="StoreInspectMenu_EquipOwnedItem"></a>
### StoreInspectMenu_EquipOwnedItem

```
void StoreInspectMenu_EquipOwnedItem( ItemFlavor itemFlavToEquip, StoreInspectUIData uiData )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_store_inspect.nut`

<a id="StoreInspectMenu_IsItemPresentationSupported"></a>
### StoreInspectMenu_IsItemPresentationSupported

```
bool StoreInspectMenu_IsItemPresentationSupported( ItemFlavor itemFlav )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_store_inspect.nut`

<a id="StoreInspectMenu_SetStoreOfferData"></a>
### StoreInspectMenu_SetStoreOfferData

```
void StoreInspectMenu_SetStoreOfferData( array<GRXScriptOffer> storeOffers, bool isEventShopDialog = false )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_store_inspect.nut`

<a id="StoreInspectMenu_UpdatePrices"></a>
### StoreInspectMenu_UpdatePrices

```
void StoreInspectMenu_UpdatePrices( GRXScriptOffer storeOffer, StoreInspectOfferData offerData, StoreInspectUIData uiData )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_store_inspect.nut`

<a id="StoreInspectMenu_UpdatePurchaseButton"></a>
### StoreInspectMenu_UpdatePurchaseButton

```
void StoreInspectMenu_UpdatePurchaseButton( GRXScriptOffer storeOffer, StoreInspectOfferData offerData, StoreInspectUIData uiData )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_store_inspect.nut`

<a id="StoreInspectOfferData"></a>
### StoreInspectOfferData

```
struct StoreInspectOfferData
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/menu_store_inspect.nut`

```
string originalPriceStr
string displayedPriceStr
string purchaseText
string purchaseDescText
string giftText
string giftDescText
string giftTooltipTitleText
string giftTooltipDescText
int discountPct
int itemCount
int originalPrice
int displayedPrice
int purchaseLimit
bool isOwnedItemEquippable
bool isPurchasable
bool canAfford
bool isDualCurrency
bool isEventShopDialog
array<GRXScriptOffer> currentOffers
array<ItemFlavor> itemFlavors
array<ItemFlavor> packsToBrowse
array<GRXStoreOfferItem> displayItems
array<string> exclusiveItems
```

<a id="StoreInspectUIData"></a>
### StoreInspectUIData

```
struct StoreInspectUIData
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/menu_store_inspect.nut`

```
var discountInfo
var purchaseButton
var giftablePurchaseButton
var giftButton
var browseLootPoolButton
var skinRequiredDisclaimer
```

<a id="StoreMilestoneEvents_SendPageViewInfoPage"></a>
### StoreMilestoneEvents_SendPageViewInfoPage

```
void StoreMilestoneEvents_SendPageViewInfoPage( string infoPageName )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_store_milestone_events.nut`

<a id="StoreMilestoneEvents_SendPageViewMilestoneOffer"></a>
### StoreMilestoneEvents_SendPageViewMilestoneOffer

```
void StoreMilestoneEvents_SendPageViewMilestoneOffer( int buttonIndex, string offerName, bool isReward = false )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_store_milestone_events.nut`

<a id="StoreMilestoneEvents_SendPageViewPurchaseDialog"></a>
### StoreMilestoneEvents_SendPageViewPurchaseDialog

```
void StoreMilestoneEvents_SendPageViewPurchaseDialog( bool asGift )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_store_milestone_events.nut`

<a id="StoreMilestoneMenu_AddOnTabChangedCallback"></a>
### StoreMilestoneMenu_AddOnTabChangedCallback

```
void StoreMilestoneMenu_AddOnTabChangedCallback( void functionref( string ) func )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_store_milestone_events.nut`

<a id="StoreMilestoneMenu_RemoveOnTabChangedCallback"></a>
### StoreMilestoneMenu_RemoveOnTabChangedCallback

```
void StoreMilestoneMenu_RemoveOnTabChangedCallback( void functionref( string ) func )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_store_milestone_events.nut`

<a id="StoreMythicInspectMenu_AttemptOpenWithOffer"></a>
### StoreMythicInspectMenu_AttemptOpenWithOffer

```
void StoreMythicInspectMenu_AttemptOpenWithOffer( GRXScriptOffer offer )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_store_mythic_inspect.nut`

<a id="StoreMythicInspectMenu_SetStoreOfferData"></a>
### StoreMythicInspectMenu_SetStoreOfferData

```
void StoreMythicInspectMenu_SetStoreOfferData( array<GRXScriptOffer> storeOffers )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_store_mythic_inspect.nut`

<a id="StoryEventAboutDialog_SetEvent"></a>
### StoryEventAboutDialog_SetEvent

```
void StoryEventAboutDialog_SetEvent( ItemFlavor event )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/story_event_about.nut`

<a id="SurfFpsCap_Init"></a>
### SurfFpsCap_Init

```
void SurfFpsCap_Init(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_surf_fps_cap.nut`

<a id="Survival_AddPassthroughCommandsToMenu"></a>
### Survival_AddPassthroughCommandsToMenu

```
void Survival_AddPassthroughCommandsToMenu( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_survival_inventory.nut`

<a id="SURVIVAL_CanPickupItem"></a>
### SURVIVAL_CanPickupItem

```
bool SURVIVAL_CanPickupItem( LootData data )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/survival_ground_list.nut`

<a id="Survival_CommonButtonInit"></a>
### Survival_CommonButtonInit

```
void Survival_CommonButtonInit( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_survival_quick_inventory_v2.nut`

<a id="Survival_FreeRespawns_PopulateAboutText"></a>
### Survival_FreeRespawns_PopulateAboutText

```
array< featureTutorialTab > Survival_FreeRespawns_PopulateAboutText(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/gamemodes_default_about_dialogs.gnut`

<a id="Survival_Hardcore_PopulateAboutText"></a>
### Survival_Hardcore_PopulateAboutText

```
array< featureTutorialTab > Survival_Hardcore_PopulateAboutText(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/survival_hardcore_about.nut`

<a id="Survival_Heatwave_PopulateAboutText"></a>
### Survival_Heatwave_PopulateAboutText

```
array< featureTutorialTab > Survival_Heatwave_PopulateAboutText(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/survival_heatwave_about.nut`

<a id="SURVIVAL_IsAnInventoryMenuOpened"></a>
### SURVIVAL_IsAnInventoryMenuOpened

```
bool SURVIVAL_IsAnInventoryMenuOpened(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_survival_inventory.nut`

<a id="Survival_MythicS24_AppendAboutText"></a>
### Survival_MythicS24_AppendAboutText

```
void Survival_MythicS24_AppendAboutText( array<featureTutorialTab> tabs )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/gamemodes_default_about_dialogs.gnut`

<a id="Survival_MythicS24_PopulateAboutText"></a>
### Survival_MythicS24_PopulateAboutText

```
array< featureTutorialTab > Survival_MythicS24_PopulateAboutText(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/gamemodes_default_about_dialogs.gnut`

<a id="Survival_Power_Sword_AppendAboutText"></a>
### Survival_Power_Sword_AppendAboutText

```
void Survival_Power_Sword_AppendAboutText( array<featureTutorialTab> tabs )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/survival_power_sword_about.nut`

<a id="Survival_Power_Sword_PopulateAboutText"></a>
### Survival_Power_Sword_PopulateAboutText

```
array< featureTutorialTab > Survival_Power_Sword_PopulateAboutText(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/survival_power_sword_about.nut`

<a id="Survival_Quads_AppendAboutText"></a>
### Survival_Quads_AppendAboutText

```
void Survival_Quads_AppendAboutText( array<featureTutorialTab> tabs )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/gamemodes_default_about_dialogs.gnut`

<a id="Survival_Quads_PopulateAboutText"></a>
### Survival_Quads_PopulateAboutText

```
array< featureTutorialTab > Survival_Quads_PopulateAboutText(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/gamemodes_default_about_dialogs.gnut`

<a id="Survival_Quickmatch_PopulateAboutText"></a>
### Survival_Quickmatch_PopulateAboutText

```
array< featureTutorialTab > Survival_Quickmatch_PopulateAboutText(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/survival_quickmatch_about.nut`

<a id="Survival_RegisterInventoryMenu"></a>
### Survival_RegisterInventoryMenu

```
void Survival_RegisterInventoryMenu( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_survival_inventory.nut`

<a id="Survival_RocketBR_AppendAboutText"></a>
### Survival_RocketBR_AppendAboutText

```
void Survival_RocketBR_AppendAboutText( array<featureTutorialTab> tabs )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/survival_rocket_br_about.nut`

<a id="Survival_RocketBR_PopulateAboutText"></a>
### Survival_RocketBR_PopulateAboutText

```
array< featureTutorialTab > Survival_RocketBR_PopulateAboutText(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/survival_rocket_br_about.nut`

<a id="Survival_Solos_PopulateAboutText"></a>
### Survival_Solos_PopulateAboutText

```
array< featureTutorialTab > Survival_Solos_PopulateAboutText(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/survival_solos_about.nut`

<a id="Survival_Strikeout_PopulateAboutText"></a>
### Survival_Strikeout_PopulateAboutText

```
array< featureTutorialTab > Survival_Strikeout_PopulateAboutText(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/survival_strikeout_about.nut`

<a id="SurvivalBR_PopulateAboutText"></a>
### SurvivalBR_PopulateAboutText

```
array< featureTutorialTab > SurvivalBR_PopulateAboutText(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/survival_about.nut`

<a id="SurvivalGroundItem_IsHeader"></a>
### SurvivalGroundItem_IsHeader

```
bool SurvivalGroundItem_IsHeader( int index )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_survival_quick_inventory_v2.nut`

<a id="SurvivalGroundItem_SetGroundItemCount"></a>
### SurvivalGroundItem_SetGroundItemCount

```
void SurvivalGroundItem_SetGroundItemCount( int count )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_survival_quick_inventory_v2.nut`

<a id="SurvivalGroundItem_SetGroundItemHeader"></a>
### SurvivalGroundItem_SetGroundItemHeader

```
void SurvivalGroundItem_SetGroundItemHeader( int index, bool isHeader )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_survival_quick_inventory_v2.nut`

<a id="SurvivalGroundList_LevelInit"></a>
### SurvivalGroundList_LevelInit

```
void SurvivalGroundList_LevelInit(  )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/survival_ground_list.nut`

<a id="SurvivalGroundListUpdateParams"></a>
### SurvivalGroundListUpdateParams

```
struct SurvivalGroundListUpdateParams
```
- kind script; VM CLIENT; family ui; struct; source `scripts/vscripts/ui/survival_ground_list.nut`

```
entity player
array<entity> currentLootEnts
bool isBlackMarket
int blackMarketUseCount
```

<a id="SurvivalInventory_AreDividersEnabled"></a>
### SurvivalInventory_AreDividersEnabled

```
bool SurvivalInventory_AreDividersEnabled(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_survival_quick_inventory_v2.nut`

<a id="SurvivalInventory_SetBGVisible"></a>
### SurvivalInventory_SetBGVisible

```
void SurvivalInventory_SetBGVisible( bool visible )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_survival_inventory.nut`

<a id="SurvivalInventoryMenu_BeginUpdate"></a>
### SurvivalInventoryMenu_BeginUpdate

```
void SurvivalInventoryMenu_BeginUpdate(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_survival_inventory.nut`

<a id="SurvivalInventoryMenu_EndUpdate"></a>
### SurvivalInventoryMenu_EndUpdate

```
void SurvivalInventoryMenu_EndUpdate(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_survival_inventory.nut`

<a id="SurvivalInventoryMenu_GetInventoryLimit"></a>
### SurvivalInventoryMenu_GetInventoryLimit

```
int SurvivalInventoryMenu_GetInventoryLimit(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_survival_inventory.nut`

<a id="SurvivalInventoryMenu_GetInventoryLimitMax"></a>
### SurvivalInventoryMenu_GetInventoryLimitMax

```
int SurvivalInventoryMenu_GetInventoryLimitMax(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_survival_inventory.nut`

<a id="SurvivalInventoryMenu_GetMaxInventoryLimit"></a>
### SurvivalInventoryMenu_GetMaxInventoryLimit

```
int SurvivalInventoryMenu_GetMaxInventoryLimit(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_survival_inventory.nut`

<a id="SurvivalInventoryMenu_SetEquipmentButtonFxState"></a>
### SurvivalInventoryMenu_SetEquipmentButtonFxState

```
void SurvivalInventoryMenu_SetEquipmentButtonFxState( string equipmentType, bool fxEnabled = false )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_survival_quick_inventory_v2.nut`

<a id="SurvivalInventoryMenu_SetInventoryLimit"></a>
### SurvivalInventoryMenu_SetInventoryLimit

```
void SurvivalInventoryMenu_SetInventoryLimit( int limit )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_survival_inventory.nut`

<a id="SurvivalInventoryMenu_SetInventoryLimitMax"></a>
### SurvivalInventoryMenu_SetInventoryLimitMax

```
void SurvivalInventoryMenu_SetInventoryLimitMax( int limitMax )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_survival_inventory.nut`

<a id="SurvivalInventoryMenu_SetSpaceForSling"></a>
### SurvivalInventoryMenu_SetSpaceForSling

```
void SurvivalInventoryMenu_SetSpaceForSling( bool hasSling, bool useGenericSlingStyle = false )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_survival_quick_inventory_v2.nut`

<a id="SurvivalInventoryMenu_UpdateInventoryCharacter"></a>
### SurvivalInventoryMenu_UpdateInventoryCharacter

```
void SurvivalInventoryMenu_UpdateInventoryCharacter(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_survival_inventory.nut`

<a id="SurvivalMenu_AckAction"></a>
### SurvivalMenu_AckAction

```
void SurvivalMenu_AckAction(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_survival_inventory.nut`

<a id="SurvivalMenu_OnAction"></a>
### SurvivalMenu_OnAction

```
void SurvivalMenu_OnAction(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_survival_inventory.nut`

<a id="SurvivalMenuSwapToMelee"></a>
### SurvivalMenuSwapToMelee

```
void SurvivalMenuSwapToMelee( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_survival_inventory.nut`

<a id="SurvivalMenuSwapToOrdnance"></a>
### SurvivalMenuSwapToOrdnance

```
void SurvivalMenuSwapToOrdnance( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_survival_inventory.nut`

<a id="SurvivalMenuSwapWeapon"></a>
### SurvivalMenuSwapWeapon

```
void SurvivalMenuSwapWeapon( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_survival_inventory.nut`

<a id="SurvivalQuickInventory_NavigateBack"></a>
### SurvivalQuickInventory_NavigateBack

```
void SurvivalQuickInventory_NavigateBack(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_survival_quick_inventory_v2.nut`

<a id="SurvivalQuickInventory_OnUpdate"></a>
### SurvivalQuickInventory_OnUpdate

```
void SurvivalQuickInventory_OnUpdate(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_survival_quick_inventory_v2.nut`

<a id="SurvivalQuickInventory_OpenSwapForItem"></a>
### SurvivalQuickInventory_OpenSwapForItem

```
void SurvivalQuickInventory_OpenSwapForItem( string guid )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_survival_quick_swap.nut`

<a id="SurvivalQuickInventory_SetClientUpdateDefaultTooltipData"></a>
### SurvivalQuickInventory_SetClientUpdateDefaultTooltipData

```
void SurvivalQuickInventory_SetClientUpdateDefaultTooltipData( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_survival_quick_inventory_v2.nut`

<a id="SurvivalQuickInventory_SetEmptyTooltipForSlot"></a>
### SurvivalQuickInventory_SetEmptyTooltipForSlot

```
void SurvivalQuickInventory_SetEmptyTooltipForSlot( var button, string title, int commsAction, int tooltipFlags )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_survival_quick_inventory_v2.nut`

<a id="SurvivalQuickInventory_SetHudElementVisibility"></a>
### SurvivalQuickInventory_SetHudElementVisibility

```
void SurvivalQuickInventory_SetHudElementVisibility( string elementName, bool isVisible )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_survival_quick_inventory_v2.nut`

<a id="SurvivalQuickInventory_UpdateEquipmentForActiveWeapon"></a>
### SurvivalQuickInventory_UpdateEquipmentForActiveWeapon

```
void SurvivalQuickInventory_UpdateEquipmentForActiveWeapon( int activeWeaponSlot )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_survival_quick_inventory_v2.nut`

<a id="SurvivalQuickInventory_UpdateWeaponSlot"></a>
### SurvivalQuickInventory_UpdateWeaponSlot

```
void SurvivalQuickInventory_UpdateWeaponSlot( int weaponSlot, int skinTier, string skinName, string charmName, bool allowSkipSwap )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_survival_quick_inventory_v2.nut`

<a id="SurvivalQuickSwapMenu_DoQuickSwap"></a>
### SurvivalQuickSwapMenu_DoQuickSwap

```
void SurvivalQuickSwapMenu_DoQuickSwap( int backpackSlot, entity deathBoxEnt )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_survival_quick_swap.nut`

<a id="SurvivalUnhinged_AppendAboutText"></a>
### SurvivalUnhinged_AppendAboutText

```
void SurvivalUnhinged_AppendAboutText( array<featureTutorialTab> tabs )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/survival_unhinged_about.nut`

<a id="SurvivalUnhinged_PopulateAboutText"></a>
### SurvivalUnhinged_PopulateAboutText

```
array< featureTutorialTab > SurvivalUnhinged_PopulateAboutText(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/survival_unhinged_about.nut`

<a id="SWAT_PopulateAboutText"></a>
### SWAT_PopulateAboutText

```
array< featureTutorialTab > SWAT_PopulateAboutText(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/mode_TDM_about.nut`

<a id="SyncUIVars"></a>
### SyncUIVars

```
void SyncUIVars( entity player )
```
- kind script; VM SERVER; family ui; source `scripts/vscripts/ui/ui_vars.gnut`

<a id="Tab_GetTabDefByBodyName"></a>
### Tab_GetTabDefByBodyName

```
TabDef Tab_GetTabDefByBodyName( TabData tabData, string bodyName )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="Tab_GetTabIndexByBodyName"></a>
### Tab_GetTabIndexByBodyName

```
int Tab_GetTabIndexByBodyName( TabData tabData, string bodyName )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="TabData"></a>
### TabData

```
struct TabData
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/_tabs.nut`

```
var parentPanel
var tabPanel
array<var> tabButtons
array<TabDef> tabDefs
int activeTabIdx = INVALID_TAB_INDEX
string tabRightSound = " "
string tabLeftSound = " "
bool tabNavigationDisabled = false
bool centerTabs = false
int selectedExtraWidth = 0
float selectedScaleAnimationTime = 0.15
bool forcePrimaryNav = false
bool sendCloseEventsToChildTabs = false
bool sendOpenEventsToChildTabs = false
bool hideIfSingleTab = true
string routeNavigationOwner = ""
bool routeNavigationEdgesDirty = true
table<int, void functionref()> tabNavigationEndCallbacks
void functionref( TabDef ) tabNavigationCallbacks
bool customFirstTabButton = false
bool groupNavHints = false
asset bannerLogoImage = $""
float bannerLogoScale = 1.0
vector bannerLogoOffset = <0.0, 0.0, 0.0>
float bannerLogoWidth = 1.0
float bannerLogoHeight = 1.0
string bannerTitle = ""
string bannerHeader = ""
string callToActionHeader = ""
string callToActionTitle = ""
float callToActionWidth = 190.0
vector bannerHeaderTextColor = <1.0, 1.0, 1.0>
vector bannerTitleTextColor = <1.0, 1.0, 1.0>
bool useGRXData = false
var background = null
void functionref( TabData tabData ) bannerUpdateCallback = null
int initialFirstTabButtonWidth = -1
int initialFirstTabButtonXPos = -1
int initialSecondTabButtonXPos = -1
float lastTapLeftTime = 0
float lastTapRightTime = 0
```

<a id="TabDef"></a>
### TabDef

```
struct TabDef
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/ui_vscript.gnut`

```
var button
var panel
var parentPanel
string title = ""
asset icon = $""
bool isHeaderOnly = false
bool visible = true
bool enabled = true
bool new = false
bool isActive = false
bool isBeta = false
bool functionref( var panel, int destinationTabIndex ) canNavigateFunc = null
CTAData ornull ctaData
bool isBannerLogoSmall = false
bool useCustomColors = false
bool useSeasonalColors = false
vector customDefaultTextCol = <1.0, 1.0, 1.0>
vector customFocusedBGCol = <1.0, 1.0, 1.0>
vector customFocusedBarCol = <1.0, 1.0, 1.0>
vector customSelectedBGCol = <1.0, 1.0, 1.0>
vector customSelectedBarCol = <1.0, 1.0, 1.0>
vector customSelectedTextCol = <1.0, 1.0, 1.0>
vector customGlowFocusedCol = <1.0, 1.0, 1.0>
vector customNewColor = <1.0, 1.0, 1.0>
asset leftSideImage = $""
asset centerImage = $""
asset rightSideImage = $""
float imageUnselectedAlpha = 0.5
float imageSelectedAlpha = 1.0
asset centerRuiAsset = $""
asset currentCenterRuiAsset = $""
var currentCenterRui = $""
bool useTapHoldLogic = false
bool hideSubtabPips = false
bool routeNavigationEdge = true
string routeDestinationUrl = ""
string routeSourceUrl = ""
string routeActionName = ""
string routeActionKind = " "
```

<a id="Tabs_RebuildAllNavigationEdges"></a>
### Tabs_RebuildAllNavigationEdges

```
void Tabs_RebuildAllNavigationEdges(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="TDM_PopulateAboutText"></a>
### TDM_PopulateAboutText

```
array< featureTutorialTab > TDM_PopulateAboutText(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/mode_TDM_about.nut`

<a id="TEMP_CursorInElementBounds"></a>
### TEMP_CursorInElementBounds

```
bool TEMP_CursorInElementBounds( var element )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menu_utility.nut`

<a id="ThematicEventAboutPage_Init"></a>
### ThematicEventAboutPage_Init

```
void ThematicEventAboutPage_Init( var newMenuArg )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_thematic_event_about.nut`

<a id="ToggleApexCoinsWalletModal"></a>
### ToggleApexCoinsWalletModal

```
void ToggleApexCoinsWalletModal( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_store.nut`

<a id="ToggleCrossplaySettingThread"></a>
### ToggleCrossplaySettingThread

```
void ToggleCrossplaySettingThread(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_hud_options.nut`

<a id="ToggleExoticShardsWalletModal"></a>
### ToggleExoticShardsWalletModal

```
void ToggleExoticShardsWalletModal( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_store.nut`

<a id="ToggleFillWithBotsVisibility"></a>
### ToggleFillWithBotsVisibility

```
void ToggleFillWithBotsVisibility(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_custom_match_options_select.nut`

<a id="ToggleOptIn"></a>
### ToggleOptIn

```
void ToggleOptIn( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_system.nut`

<a id="TogglePrivateMatchGameStatusMenu"></a>
### TogglePrivateMatchGameStatusMenu

```
void TogglePrivateMatchGameStatusMenu( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_gamestatus_private_match.nut`

<a id="ToggleRenameButtonVisibility"></a>
### ToggleRenameButtonVisibility

```
void ToggleRenameButtonVisibility(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_custom_match_options_select.nut`

<a id="ToggleVisibilityShareToken"></a>
### ToggleVisibilityShareToken

```
void ToggleVisibilityShareToken( bool isVisible )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_custom_match_token_share.nut`

<a id="ToolTips_AddMenu"></a>
### ToolTips_AddMenu

```
void ToolTips_AddMenu( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/sh_tooltips.nut`

<a id="ToolTips_HideTooltipUntilRefocus"></a>
### ToolTips_HideTooltipUntilRefocus

```
void ToolTips_HideTooltipUntilRefocus( var element )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/sh_tooltips.nut`

<a id="ToolTips_MenuClosed"></a>
### ToolTips_MenuClosed

```
void ToolTips_MenuClosed( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/sh_tooltips.nut`

<a id="ToolTips_MenuOpened"></a>
### ToolTips_MenuOpened

```
void ToolTips_MenuOpened( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/sh_tooltips.nut`

<a id="ToolTips_SetMenuTooltipVisible"></a>
### ToolTips_SetMenuTooltipVisible

```
void ToolTips_SetMenuTooltipVisible( var panel, bool visible )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/sh_tooltips.nut`

<a id="TranslateBackpackGridPosition"></a>
### TranslateBackpackGridPosition

```
int TranslateBackpackGridPosition( int position )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_survival_quick_inventory_v2.nut`

<a id="TreasureHunt_PopulateAboutText"></a>
### TreasureHunt_PopulateAboutText

```
array< featureTutorialTab > TreasureHunt_PopulateAboutText(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/freedm_about.nut`

<a id="TriggerVideoEnd"></a>
### TriggerVideoEnd

```
void TriggerVideoEnd(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_play_video.nut`

<a id="TryCloseMatchLeaderboard"></a>
### TryCloseMatchLeaderboard

```
void TryCloseMatchLeaderboard(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/FlowstateLeaderboard/leaderboard.nut`

<a id="TryCloseSurvivalInventory"></a>
### TryCloseSurvivalInventory

```
void TryCloseSurvivalInventory( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_survival_inventory.nut`

<a id="TryCloseSurvivalInventoryFromDamage"></a>
### TryCloseSurvivalInventoryFromDamage

```
void TryCloseSurvivalInventoryFromDamage( var button )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_survival_inventory.nut`

<a id="TryDisplayBattlePassAwards"></a>
### TryDisplayBattlePassAwards

```
bool TryDisplayBattlePassAwards( bool playSound = false, bool threaded = true )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="TryExpandShorthandRoutePath"></a>
### TryExpandShorthandRoutePath

```
NavigateToNormalizeUrlResult TryExpandShorthandRoutePath( string routePath )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_route_navigate.gnut`

<a id="TryOpenSurvey"></a>
### TryOpenSurvey

```
bool TryOpenSurvey( int surveyType, string postMatchSurveyMatchId = "", float postMatchSurveySampleRateLowerBound = 1.0 )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_surveys.nut`

<a id="TryRunDialogFlowThread"></a>
### TryRunDialogFlowThread

```
void TryRunDialogFlowThread(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="TryUpdatePartyInvitePresence"></a>
### TryUpdatePartyInvitePresence

```
void TryUpdatePartyInvitePresence( EadpPresenceData presence )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/social_event_popup.nut`

<a id="TutorialHint_GetHeader"></a>
### TutorialHint_GetHeader

```
string TutorialHint_GetHeader(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/tutorial_hints.nut`

<a id="TutorialHint_OnClosed"></a>
### TutorialHint_OnClosed

```
void TutorialHint_OnClosed( string modalName )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/tutorial_hints.nut`

<a id="TutorialHint_PopulateAbilityScreen"></a>
### TutorialHint_PopulateAbilityScreen

```
array< featureTutorialTab > TutorialHint_PopulateAbilityScreen(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/tutorial_hints.nut`

<a id="TutorialHint_PopulateHealingScreen"></a>
### TutorialHint_PopulateHealingScreen

```
array< featureTutorialTab > TutorialHint_PopulateHealingScreen(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/tutorial_hints.nut`

<a id="TutorialHint_PopulateRingScreen"></a>
### TutorialHint_PopulateRingScreen

```
array< featureTutorialTab > TutorialHint_PopulateRingScreen(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/tutorial_hints.nut`

<a id="TutorialHint_PopulateTutorialOverviewScreen"></a>
### TutorialHint_PopulateTutorialOverviewScreen

```
array< featureTutorialTab > TutorialHint_PopulateTutorialOverviewScreen(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/tutorial_hints.nut`

<a id="TutorialHint_PopulateWeaponScreen"></a>
### TutorialHint_PopulateWeaponScreen

```
array< featureTutorialTab > TutorialHint_PopulateWeaponScreen(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/tutorial_hints.nut`

<a id="UI_ClearRespawnOverlay"></a>
### UI_ClearRespawnOverlay

```
void UI_ClearRespawnOverlay(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_respawn_overlay.nut`

<a id="UI_CloseControlSpawnMenu"></a>
### UI_CloseControlSpawnMenu

```
void UI_CloseControlSpawnMenu(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_control_respawn_menu.nut`

<a id="UI_CloseCrossProgressionDialog"></a>
### UI_CloseCrossProgressionDialog

```
void UI_CloseCrossProgressionDialog(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/cross_progression_dialog.nut`

<a id="UI_CloseDeathScreenMenu"></a>
### UI_CloseDeathScreenMenu

```
void UI_CloseDeathScreenMenu(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_death_screen.nut`

<a id="UI_CloseEventShopSweepstakesFlowDialog"></a>
### UI_CloseEventShopSweepstakesFlowDialog

```
void UI_CloseEventShopSweepstakesFlowDialog(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/event_shop_sweepstakes_flow_dialog.nut`

<a id="UI_CloseEventShopSweepstakesRulesDialog"></a>
### UI_CloseEventShopSweepstakesRulesDialog

```
void UI_CloseEventShopSweepstakesRulesDialog(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/event_shop_sweepstakes_rules_dialog.nut`

<a id="UI_CloseEventShopTierDialog"></a>
### UI_CloseEventShopTierDialog

```
void UI_CloseEventShopTierDialog(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/event_shop_tier_dialog.nut`

<a id="UI_CloseFeatureTutorialDialog"></a>
### UI_CloseFeatureTutorialDialog

```
void UI_CloseFeatureTutorialDialog(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/feature_tutorial.nut`

<a id="UI_CrossProgressionDialog_SetHeight"></a>
### UI_CrossProgressionDialog_SetHeight

```
void UI_CrossProgressionDialog_SetHeight( float height )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/cross_progression_dialog.nut`

<a id="UI_CrossProgressionDialog_UpdateHeader"></a>
### UI_CrossProgressionDialog_UpdateHeader

```
void UI_CrossProgressionDialog_UpdateHeader( string title, string subtitle )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/cross_progression_dialog.nut`

<a id="UI_CurrentPlaylistHasFeatureTutorialTabs"></a>
### UI_CurrentPlaylistHasFeatureTutorialTabs

```
bool UI_CurrentPlaylistHasFeatureTutorialTabs(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/feature_tutorial.nut`

<a id="UI_DeathScreenFadeInBlur"></a>
### UI_DeathScreenFadeInBlur

```
void UI_DeathScreenFadeInBlur( bool fadeInBlur )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_death_screen.nut`

<a id="UI_DeathScreenHideTabs"></a>
### UI_DeathScreenHideTabs

```
void UI_DeathScreenHideTabs( bool hide )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_death_screen.nut`

<a id="UI_DeathScreenSetBannerCraftingStatus"></a>
### UI_DeathScreenSetBannerCraftingStatus

```
void UI_DeathScreenSetBannerCraftingStatus( bool bannerCanBeCrafter )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_death_screen.nut`

<a id="UI_DeathScreenSetBlockPlayer"></a>
### UI_DeathScreenSetBlockPlayer

```
void UI_DeathScreenSetBlockPlayer( string eaid, string hardware )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_death_screen.nut`

<a id="UI_DeathScreenSetCanReportRecapPlayer"></a>
### UI_DeathScreenSetCanReportRecapPlayer

```
void UI_DeathScreenSetCanReportRecapPlayer( bool canReport )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_death_screen.nut`

<a id="UI_DeathScreenSetCanReportSpectatePlayer"></a>
### UI_DeathScreenSetCanReportSpectatePlayer

```
void UI_DeathScreenSetCanReportSpectatePlayer( bool canReport )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_death_screen.nut`

<a id="UI_DeathScreenSetObserverMode"></a>
### UI_DeathScreenSetObserverMode

```
void UI_DeathScreenSetObserverMode( int observerMode )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_death_screen.nut`

<a id="UI_DeathScreenSetRespawnStatus"></a>
### UI_DeathScreenSetRespawnStatus

```
void UI_DeathScreenSetRespawnStatus( int respawnStatus )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_death_screen.nut`

<a id="UI_DeathScreenSetSpectateTargetCount"></a>
### UI_DeathScreenSetSpectateTargetCount

```
void UI_DeathScreenSetSpectateTargetCount( int targetCount )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_death_screen.nut`

<a id="UI_DeathScreenUpdateHeader"></a>
### UI_DeathScreenUpdateHeader

```
void UI_DeathScreenUpdateHeader(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_death_screen.nut`

<a id="UI_EnableDeathScreenTab"></a>
### UI_EnableDeathScreenTab

```
void UI_EnableDeathScreenTab( int tabIndex, bool enable )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_death_screen.nut`

<a id="UI_FeatureTutorialDialog_BuildDetailsData"></a>
### UI_FeatureTutorialDialog_BuildDetailsData

```
featureTutorialData UI_FeatureTutorialDialog_BuildDetailsData( string title = "", string description = "", asset image = $"", array< string > descArgs = ["", "", "", "", "", ""], table< string, string > tableData = {}, float columnWidth = 400 )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/feature_tutorial.nut`

<a id="UI_FeatureTutorialDialog_IsEmbeddedActive"></a>
### UI_FeatureTutorialDialog_IsEmbeddedActive

```
bool UI_FeatureTutorialDialog_IsEmbeddedActive(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/feature_tutorial.nut`

<a id="UI_FeatureTutorialDialog_RefreshEmbeddedPanel"></a>
### UI_FeatureTutorialDialog_RefreshEmbeddedPanel

```
void UI_FeatureTutorialDialog_RefreshEmbeddedPanel( var panel )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/feature_tutorial.nut`

<a id="UI_FS_Scenarios_OpenStandings"></a>
### UI_FS_Scenarios_OpenStandings

```
void UI_FS_Scenarios_OpenStandings(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/fs_scenarios/scenarios_ui.nut`

<a id="UI_FS_Scenarios_SetStanding"></a>
### UI_FS_Scenarios_SetStanding

```
void UI_FS_Scenarios_SetStanding( int standingType, int scoreType, int value, int count )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/fs_scenarios/scenarios_ui.nut`

<a id="UI_FS_Scenarios_StandingsReady"></a>
### UI_FS_Scenarios_StandingsReady

```
void UI_FS_Scenarios_StandingsReady(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/fs_scenarios/scenarios_ui.nut`

<a id="UI_GetDeathScreenRequeueElement"></a>
### UI_GetDeathScreenRequeueElement

```
var UI_GetDeathScreenRequeueElement(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_death_screen.nut`

<a id="UI_IsFullPartyConnectedForRequeue"></a>
### UI_IsFullPartyConnectedForRequeue

```
bool UI_IsFullPartyConnectedForRequeue(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_death_screen.nut`

<a id="UI_IsReadyForRequeue"></a>
### UI_IsReadyForRequeue

```
bool UI_IsReadyForRequeue(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_death_screen.nut`

<a id="UI_IsSpawnMapOpen"></a>
### UI_IsSpawnMapOpen

```
bool UI_IsSpawnMapOpen(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_control_respawn_menu.nut`

<a id="UI_MapEditor_OnFav"></a>
### UI_MapEditor_OnFav

```
void UI_MapEditor_OnFav( int id )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_mapeditor_models.nut`

<a id="UI_MapEditor_OnFavClear"></a>
### UI_MapEditor_OnFavClear

```
void UI_MapEditor_OnFavClear(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_mapeditor_models.nut`

<a id="UI_MapEditor_OnKeys"></a>
### UI_MapEditor_OnKeys

```
void UI_MapEditor_OnKeys( string k0, string k1, string k2 )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_mapeditor_models.nut`

<a id="UI_MapEditor_OnModelInfo"></a>
### UI_MapEditor_OnModelInfo

```
void UI_MapEditor_OnModelInfo( int id, int collision, float sx, float sy, float sz )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_mapeditor_models.nut`

<a id="UI_MapEditor_OnOpts"></a>
### UI_MapEditor_OnOpts

```
void UI_MapEditor_OnOpts( int opts )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_mapeditor_models.nut`

<a id="UI_MapEditor_OnPackRefused"></a>
### UI_MapEditor_OnPackRefused

```
void UI_MapEditor_OnPackRefused( int bit, int reason )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_mapeditor_models.nut`

<a id="UI_MapEditor_OnSelection"></a>
### UI_MapEditor_OnSelection

```
void UI_MapEditor_OnSelection( int catalogId, int specialId )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_mapeditor_models.nut`

<a id="UI_MapEditor_OnSlot"></a>
### UI_MapEditor_OnSlot

```
void UI_MapEditor_OnSlot( int slot, int kind, int id, string label )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_mapeditor_models.nut`

<a id="UI_MapEditor_SetActivePackMask"></a>
### UI_MapEditor_SetActivePackMask

```
void UI_MapEditor_SetActivePackMask( int mask )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_mapeditor_models.nut`

<a id="UI_MapEditPreview_OnMessage"></a>
### UI_MapEditPreview_OnMessage

```
void UI_MapEditPreview_OnMessage( string msg )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_mapeditor_models.nut`

<a id="UI_MapEditPreview_OnSlot"></a>
### UI_MapEditPreview_OnSlot

```
void UI_MapEditPreview_OnSlot( int slot )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_mapeditor_models.nut`

<a id="UI_MapEditPreview_OnState"></a>
### UI_MapEditPreview_OnState

```
void UI_MapEditPreview_OnState( float sx, float sy, float sz, float scale, float onScreenFrac, bool resident, float yaw, float pitch, float zoom )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_mapeditor_models.nut`

<a id="UI_OpenControlSpawnMenu"></a>
### UI_OpenControlSpawnMenu

```
void UI_OpenControlSpawnMenu( bool checkLastScoreboardOpened, int bestSpawnWaypointEHI )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_control_respawn_menu.nut`

<a id="UI_OpenCrossProgressionDialog"></a>
### UI_OpenCrossProgressionDialog

```
void UI_OpenCrossProgressionDialog(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/cross_progression_dialog.nut`

<a id="UI_OpenDeathScreenMenu"></a>
### UI_OpenDeathScreenMenu

```
void UI_OpenDeathScreenMenu( int tabIndex )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_death_screen.nut`

<a id="UI_OpenEventShopSweepstakesFlowDialog"></a>
### UI_OpenEventShopSweepstakesFlowDialog

```
void UI_OpenEventShopSweepstakesFlowDialog(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/event_shop_sweepstakes_flow_dialog.nut`

<a id="UI_OpenEventShopSweepstakesRulesDialog"></a>
### UI_OpenEventShopSweepstakesRulesDialog

```
void UI_OpenEventShopSweepstakesRulesDialog(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/event_shop_sweepstakes_rules_dialog.nut`

<a id="UI_OpenEventShopTierDialog"></a>
### UI_OpenEventShopTierDialog

```
void UI_OpenEventShopTierDialog(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/event_shop_tier_dialog.nut`

<a id="UI_OpenFeatureTutorialDialog"></a>
### UI_OpenFeatureTutorialDialog

```
void UI_OpenFeatureTutorialDialog( string feature = "" )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/feature_tutorial.nut`

<a id="UI_RequeueStatusChanged"></a>
### UI_RequeueStatusChanged

```
void UI_RequeueStatusChanged( bool canRequeue, bool fullPartyConnected )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_death_screen.nut`

<a id="UI_SetAllowGladCard"></a>
### UI_SetAllowGladCard

```
void UI_SetAllowGladCard( bool allowGladCard )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_death_screen.nut`

<a id="UI_SetCanShowGladCard"></a>
### UI_SetCanShowGladCard

```
void UI_SetCanShowGladCard( bool canShowGladCard )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_death_screen.nut`

<a id="UI_SetCurrentPlaylistUIRulesAsFeatureTutorial"></a>
### UI_SetCurrentPlaylistUIRulesAsFeatureTutorial

```
void UI_SetCurrentPlaylistUIRulesAsFeatureTutorial(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/feature_tutorial.nut`

<a id="UI_SetCurrentTabIndex"></a>
### UI_SetCurrentTabIndex

```
void UI_SetCurrentTabIndex( int tabIndex )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_death_screen.nut`

<a id="UI_SetDeathScreenTabTitle"></a>
### UI_SetDeathScreenTabTitle

```
void UI_SetDeathScreenTabTitle( int tabIndex, string title )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_death_screen.nut`

<a id="UI_SetIsEliminiated"></a>
### UI_SetIsEliminiated

```
void UI_SetIsEliminiated( bool isEliminated )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_death_screen.nut`

<a id="UI_SetScoreboardAnimateIn"></a>
### UI_SetScoreboardAnimateIn

```
void UI_SetScoreboardAnimateIn( var panel, float duration = 0.25 )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_teams_scoreboard.nut`

<a id="UI_SetScoreboardAnimateOut"></a>
### UI_SetScoreboardAnimateOut

```
void UI_SetScoreboardAnimateOut( var panel, float duration = 0.25 )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_teams_scoreboard.nut`

<a id="UI_SetScoreboardSortTeams"></a>
### UI_SetScoreboardSortTeams

```
void UI_SetScoreboardSortTeams( var panel, bool sortTeams )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_teams_scoreboard.nut`

<a id="UI_SetScoreboardTeamData"></a>
### UI_SetScoreboardTeamData

```
void UI_SetScoreboardTeamData( var panel, int teams, int playersPerTeam, int gamemode )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_teams_scoreboard.nut`

<a id="UI_SetScoreboardTitle"></a>
### UI_SetScoreboardTitle

```
void UI_SetScoreboardTitle( var panel, string text )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_teams_scoreboard.nut`

<a id="UI_SetScoreboardVerticalOffset"></a>
### UI_SetScoreboardVerticalOffset

```
void UI_SetScoreboardVerticalOffset( float verticalOffset )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_teams_scoreboard.nut`

<a id="UI_SetShouldShowSkip"></a>
### UI_SetShouldShowSkip

```
void UI_SetShouldShowSkip( bool shouldShowSkip )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_death_screen.nut`

<a id="UI_ShowLeaveMatchMessaging"></a>
### UI_ShowLeaveMatchMessaging

```
void UI_ShowLeaveMatchMessaging( bool useDialogBasedLeaveMatchFlow, string statusText )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_dialog.nut`

<a id="UI_SwitchToDeathScreenTab"></a>
### UI_SwitchToDeathScreenTab

```
void UI_SwitchToDeathScreenTab( int tabIndex )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_death_screen.nut`

<a id="UI_ToggleReportTooltip"></a>
### UI_ToggleReportTooltip

```
void UI_ToggleReportTooltip( var button, bool toggle )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_teams_scoreboard.nut`

<a id="UI_UpdateDeathScreenSpectatePanel"></a>
### UI_UpdateDeathScreenSpectatePanel

```
void UI_UpdateDeathScreenSpectatePanel(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_death_screen_spectate.nut`

<a id="UI_UpdateRespawnStatus"></a>
### UI_UpdateRespawnStatus

```
void UI_UpdateRespawnStatus( int respawnStatus )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_death_screen_recap.nut`

<a id="UI_UpdateSquadSummary"></a>
### UI_UpdateSquadSummary

```
void UI_UpdateSquadSummary(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_death_screen_squad_summary.nut`

<a id="UICallback_UpdateEndorsementFrameForClockUp"></a>
### UICallback_UpdateEndorsementFrameForClockUp

```
void UICallback_UpdateEndorsementFrameForClockUp( bool hasClockUpEndorsement )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_survival_quick_inventory_v2.nut`

<a id="UICodeCallback_AcceptInvite"></a>
### UICodeCallback_AcceptInvite

```
void UICodeCallback_AcceptInvite( string accesstoken, string fromxid, string from_hardware )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="UICodeCallback_ActivateMenus"></a>
### UICodeCallback_ActivateMenus

```
void UICodeCallback_ActivateMenus(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="UICodeCallback_CloseAllMenus"></a>
### UICodeCallback_CloseAllMenus

```
void UICodeCallback_CloseAllMenus(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="UICodeCallback_ClubChatLogUpdate"></a>
### UICodeCallback_ClubChatLogUpdate

```
void UICodeCallback_ClubChatLogUpdate( int chatLogIndex )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="UICodeCallback_ClubEventLogUpdate"></a>
### UICodeCallback_ClubEventLogUpdate

```
void UICodeCallback_ClubEventLogUpdate( int eventLogIndex )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="UICodeCallback_ClubMembershipNotification"></a>
### UICodeCallback_ClubMembershipNotification

```
void UICodeCallback_ClubMembershipNotification( int notification, string clubID, string clubName, string userName )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="UICodeCallback_ClubRequestFinished"></a>
### UICodeCallback_ClubRequestFinished

```
void UICodeCallback_ClubRequestFinished( int operation, int errorCode, string errorMsg )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="UICodeCallback_CodeRedemptionRequestFinished"></a>
### UICodeCallback_CodeRedemptionRequestFinished

```
void UICodeCallback_CodeRedemptionRequestFinished( int resultCode, string message, array<CodeRedemptionGrant> grants )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/code_redemption.nut`

<a id="UICodeCallback_ConsoleKeyboardClosed"></a>
### UICodeCallback_ConsoleKeyboardClosed

```
void UICodeCallback_ConsoleKeyboardClosed(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="UICodeCallback_ControllerModeChanged"></a>
### UICodeCallback_ControllerModeChanged

```
void UICodeCallback_ControllerModeChanged( bool controllerModeEnabled )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_vscript.gnut`

<a id="UICodeCallback_CustomMatchDataChanged"></a>
### UICodeCallback_CustomMatchDataChanged

```
void UICodeCallback_CustomMatchDataChanged( CustomMatch_LobbyState data )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="UICodeCallback_CustomMatchGetPlayers"></a>
### UICodeCallback_CustomMatchGetPlayers

```
void UICodeCallback_CustomMatchGetPlayers(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

<a id="UICodeCallback_CustomMatchGetPlayerUidFromHash"></a>
### UICodeCallback_CustomMatchGetPlayerUidFromHash

```
string UICodeCallback_CustomMatchGetPlayerUidFromHash( string hardware, string uidHashed )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/gamemode_select_custom_match.nut`

<a id="UICodeCallback_CustomMatchLobbyJoin"></a>
### UICodeCallback_CustomMatchLobbyJoin

```
void UICodeCallback_CustomMatchLobbyJoin( bool joinSucceeded, string playerToken )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="UICodeCallback_CustomMatchStats"></a>
### UICodeCallback_CustomMatchStats

```
void UICodeCallback_CustomMatchStats( int endTime, CustomMatch_MatchSummary summary )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="UICodeCallback_EadpClubMemberPresence"></a>
### UICodeCallback_EadpClubMemberPresence

```
void UICodeCallback_EadpClubMemberPresence( EadpPresenceData presence )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="UICodeCallback_EadpFriendsChanged"></a>
### UICodeCallback_EadpFriendsChanged

```
void UICodeCallback_EadpFriendsChanged(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="UICodeCallback_EadpInviteDataChanged"></a>
### UICodeCallback_EadpInviteDataChanged

```
void UICodeCallback_EadpInviteDataChanged(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="UICodeCallback_EadpSearchRequestFinished"></a>
### UICodeCallback_EadpSearchRequestFinished

```
void UICodeCallback_EadpSearchRequestFinished( int error, string reason, array<EadpQuerryPlayerData> results )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="UICodeCallback_ErrorDialog"></a>
### UICodeCallback_ErrorDialog

```
void UICodeCallback_ErrorDialog( string errorDetails )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="UICodeCallback_FullyConnected"></a>
### UICodeCallback_FullyConnected

```
void UICodeCallback_FullyConnected( string levelname )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="UICodeCallback_GetOnPartyServer"></a>
### UICodeCallback_GetOnPartyServer

```
void UICodeCallback_GetOnPartyServer(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_mainmenu.nut`

<a id="UICodeCallback_GiftSentNotificationHandler"></a>
### UICodeCallback_GiftSentNotificationHandler

```
void UICodeCallback_GiftSentNotificationHandler( bool success )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/gift_friend_dialog.nut`

<a id="UICodeCallback_IsInClubChat"></a>
### UICodeCallback_IsInClubChat

```
bool UICodeCallback_IsInClubChat(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="UICodeCallback_KeyBindOverwritten"></a>
### UICodeCallback_KeyBindOverwritten

```
void UICodeCallback_KeyBindOverwritten( string key, string oldBinding, string newBinding )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="UICodeCallback_KeyBindSet"></a>
### UICodeCallback_KeyBindSet

```
void UICodeCallback_KeyBindSet( string key, string newBinding )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="UICodeCallback_LevelInit"></a>
### UICodeCallback_LevelInit

```
void UICodeCallback_LevelInit( string levelname )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="UICodeCallback_LevelLoadingFinished"></a>
### UICodeCallback_LevelLoadingFinished

```
void UICodeCallback_LevelLoadingFinished( bool error )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="UICodeCallback_LevelLoadingStarted"></a>
### UICodeCallback_LevelLoadingStarted

```
bool UICodeCallback_LevelLoadingStarted( string levelname )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="UICodeCallback_LevelShutdown"></a>
### UICodeCallback_LevelShutdown

```
void UICodeCallback_LevelShutdown(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="UICodeCallback_LoadscreenFinished"></a>
### UICodeCallback_LoadscreenFinished

```
void UICodeCallback_LoadscreenFinished(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="UICodeCallback_MatchMakeExpired"></a>
### UICodeCallback_MatchMakeExpired

```
void UICodeCallback_MatchMakeExpired(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="UICodeCallback_NavigateBack"></a>
### UICodeCallback_NavigateBack

```
void UICodeCallback_NavigateBack(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="UICodeCallback_OnConnected"></a>
### UICodeCallback_OnConnected

```
void UICodeCallback_OnConnected(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="UICodeCallback_OnDetenteDisplayed"></a>
### UICodeCallback_OnDetenteDisplayed

```
void UICodeCallback_OnDetenteDisplayed(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="UICodeCallback_OnFocusChanged"></a>
### UICodeCallback_OnFocusChanged

```
void UICodeCallback_OnFocusChanged( var oldFocus, var newFocus )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="UICodeCallback_OnServerListRequestCompleted"></a>
### UICodeCallback_OnServerListRequestCompleted

```
void UICodeCallback_OnServerListRequestCompleted( bool success, string errorMsg, int serverCount )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/serverbrowser_shared.nut`

<a id="UICodeCallback_OnSpLogDisplayed"></a>
### UICodeCallback_OnSpLogDisplayed

```
void UICodeCallback_OnSpLogDisplayed(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="UICodeCallback_OnVideoOver"></a>
### UICodeCallback_OnVideoOver

```
void UICodeCallback_OnVideoOver(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_vscript.gnut`

<a id="UICodeCallback_PartyMemberAdded"></a>
### UICodeCallback_PartyMemberAdded

```
void UICodeCallback_PartyMemberAdded(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="UICodeCallback_PartyMemberRemoved"></a>
### UICodeCallback_PartyMemberRemoved

```
void UICodeCallback_PartyMemberRemoved(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="UICodeCallback_PartySpectateSlotAvailable"></a>
### UICodeCallback_PartySpectateSlotAvailable

```
void UICodeCallback_PartySpectateSlotAvailable(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="UICodeCallback_PartySpectateSlotUnavailableWaitlisted"></a>
### UICodeCallback_PartySpectateSlotUnavailableWaitlisted

```
void UICodeCallback_PartySpectateSlotUnavailableWaitlisted(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="UICodeCallback_PartyUpdated"></a>
### UICodeCallback_PartyUpdated

```
void UICodeCallback_PartyUpdated(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="UICodeCallback_PatchStateChanged"></a>
### UICodeCallback_PatchStateChanged

```
void UICodeCallback_PatchStateChanged(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="UICodeCallback_PlayerCanJoinParty"></a>
### UICodeCallback_PlayerCanJoinParty

```
bool UICodeCallback_PlayerCanJoinParty( string eaid, string firstPartyHardware, string firstPartyID )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="UICodeCallback_PlayerTAGResult"></a>
### UICodeCallback_PlayerTAGResult

```
void UICodeCallback_PlayerTAGResult( int resultCode, string tag )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_player_tag_dialog.nut`

<a id="UICodeCallback_PrivateMatchPreloadChanged"></a>
### UICodeCallback_PrivateMatchPreloadChanged

```
void UICodeCallback_PrivateMatchPreloadChanged( bool isPreloading )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_custom_match_dashboard.nut`

<a id="UICodeCallback_ReconnectFailed"></a>
### UICodeCallback_ReconnectFailed

```
void UICodeCallback_ReconnectFailed( string reason )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="UICodeCallback_RefreshSoundOptions"></a>
### UICodeCallback_RefreshSoundOptions

```
void UICodeCallback_RefreshSoundOptions(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_sound.nut`

<a id="UICodeCallback_ResolutionChanged"></a>
### UICodeCallback_ResolutionChanged

```
void UICodeCallback_ResolutionChanged( bool askForConfirmation )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_video.nut`

<a id="UICodeCallback_ToggleInGameMenu"></a>
### UICodeCallback_ToggleInGameMenu

```
void UICodeCallback_ToggleInGameMenu(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="UICodeCallback_ToggleInventoryMenu"></a>
### UICodeCallback_ToggleInventoryMenu

```
void UICodeCallback_ToggleInventoryMenu(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="UICodeCallback_ToggleMap"></a>
### UICodeCallback_ToggleMap

```
void UICodeCallback_ToggleMap(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="UICodeCallback_TryCloseDialog"></a>
### UICodeCallback_TryCloseDialog

```
bool UICodeCallback_TryCloseDialog(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="UICodeCallback_TryNavigateBack"></a>
### UICodeCallback_TryNavigateBack

```
bool UICodeCallback_TryNavigateBack(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="UICodeCallback_UIInit"></a>
### UICodeCallback_UIInit

```
void UICodeCallback_UIInit(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_vscript.gnut`

<a id="UICodeCallback_UIScriptResetComplete"></a>
### UICodeCallback_UIScriptResetComplete

```
void UICodeCallback_UIScriptResetComplete(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="UICodeCallback_UIShutdown"></a>
### UICodeCallback_UIShutdown

```
void UICodeCallback_UIShutdown(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_vscript.gnut`

<a id="UICodeCallback_UMRequestFinished"></a>
### UICodeCallback_UMRequestFinished

```
void UICodeCallback_UMRequestFinished( int result )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/promoUM.nut`

<a id="UICodeCallback_UpdateLoadingLevelName"></a>
### UICodeCallback_UpdateLoadingLevelName

```
bool UICodeCallback_UpdateLoadingLevelName( string levelname )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="UICodeCallback_UserInfoUpdated"></a>
### UICodeCallback_UserInfoUpdated

```
void UICodeCallback_UserInfoUpdated( string hardware, string uid )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="UIGlobals"></a>
### UIGlobals

```
struct UIGlobals
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/ui_vscript.gnut`

```
table menus = {}
array allMenus = []
string loadingLevel = ""
string loadedLevel = ""
array<var> activePanels = []
table signalDummy = {}
float dialogInputEnableTime = 0.0
bool isLevelShuttingDown = false
array buttonConfigs
array stickConfigs
array<void functionref()> resolutionChangedCallbacks
array<void functionref(bool)> inputModeChangeCallbacks
array<void functionref(string, string)> keyBindSetCallbacks
array<void functionref()> uiShutdownCallbacks
table<var, MenuDef> menuData
table<string, int> intVars
table<string, bool> boolVars
table<string, var> varVars
table<string, array<void functionref()> > varChangeFuncs
array<void functionref()> onLevelInitCallbacks
table panels = {}
array<var> allPanels
table<var, PanelDef> panelData
```

<a id="UIScriptResetCallback_ImagePakLoad"></a>
### UIScriptResetCallback_ImagePakLoad

```
void UIScriptResetCallback_ImagePakLoad(  )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/image_pak_load.nut`

<a id="UISetRpakLoadStatus"></a>
### UISetRpakLoadStatus

```
void UISetRpakLoadStatus( string rpakName, int status )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/image_pak_load.nut`

<a id="UIToClient_CloseQuickSwapIfOpen"></a>
### UIToClient_CloseQuickSwapIfOpen

```
void UIToClient_CloseQuickSwapIfOpen(  )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/survival_ground_list.nut`

<a id="UIToClient_DeathBoxListPanel_HandleAnalogStickScroll"></a>
### UIToClient_DeathBoxListPanel_HandleAnalogStickScroll

```
void UIToClient_DeathBoxListPanel_HandleAnalogStickScroll( entity player, float val )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/_death_box_list_panel.gnut`

<a id="UIToClient_DeathBoxListPanel_HandleScrollBarDragPress"></a>
### UIToClient_DeathBoxListPanel_HandleScrollBarDragPress

```
void UIToClient_DeathBoxListPanel_HandleScrollBarDragPress( var button )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/_death_box_list_panel.gnut`

<a id="UIToClient_DeathBoxListPanel_HandleScrollBarDragRelease"></a>
### UIToClient_DeathBoxListPanel_HandleScrollBarDragRelease

```
void UIToClient_DeathBoxListPanel_HandleScrollBarDragRelease( var button )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/_death_box_list_panel.gnut`

<a id="UIToClient_DeathBoxListPanel_OnMouseWheelScrollDown"></a>
### UIToClient_DeathBoxListPanel_OnMouseWheelScrollDown

```
void UIToClient_DeathBoxListPanel_OnMouseWheelScrollDown( var button )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/_death_box_list_panel.gnut`

<a id="UIToClient_DeathBoxListPanel_OnMouseWheelScrollUp"></a>
### UIToClient_DeathBoxListPanel_OnMouseWheelScrollUp

```
void UIToClient_DeathBoxListPanel_OnMouseWheelScrollUp( var button )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/_death_box_list_panel.gnut`

<a id="UIToClient_ItemPresentation"></a>
### UIToClient_ItemPresentation

```
void UIToClient_ItemPresentation( SettingsAssetGUID itemFlavorGUID, int level, float scale, bool showLow, var loadscreenPreviewBox, bool shouldPlayAudioPreview, string sceneRefName, bool isCompactUI = false, bool isMilestoneEvent = false, bool isBattlepassMilestone = false, bool useMenuZoomOffset = true, vector offset = <0, 0, 0>, bool showAnimationOnly = false )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="UIToClient_LoadPanelImages"></a>
### UIToClient_LoadPanelImages

```
void UIToClient_LoadPanelImages( int panelIndex, asset panelImage, asset prevImage, asset nextImage, int panelsBeforeToKeepLoaded, int panelsAfterToKeepLoaded )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/menu_comic_reader.nut`

<a id="UIToClient_ReleaseAllLoadedPakHandles"></a>
### UIToClient_ReleaseAllLoadedPakHandles

```
void UIToClient_ReleaseAllLoadedPakHandles(  )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/menu_comic_reader.nut`

<a id="UIToClient_RestrictedLootConfirmDialog_DoIt"></a>
### UIToClient_RestrictedLootConfirmDialog_DoIt

```
void UIToClient_RestrictedLootConfirmDialog_DoIt(  )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/survival_ground_list.nut`

<a id="UIToClient_SetPanelImage"></a>
### UIToClient_SetPanelImage

```
void UIToClient_SetPanelImage( var panelElement, int panelIndex, asset panelImage )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/menu_comic_reader.nut`

<a id="UIToClient_StopBattlePassScene"></a>
### UIToClient_StopBattlePassScene

```
void UIToClient_StopBattlePassScene(  )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/clui_lobby_panel_pass.nut`

<a id="UIToClient_SurvivalGroundList_OnMouseLeftPressed"></a>
### UIToClient_SurvivalGroundList_OnMouseLeftPressed

```
void UIToClient_SurvivalGroundList_OnMouseLeftPressed(  )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/survival_ground_list.nut`

<a id="UIToClient_SurvivalGroundList_OnQuickSwapItemClick"></a>
### UIToClient_SurvivalGroundList_OnQuickSwapItemClick

```
void UIToClient_SurvivalGroundList_OnQuickSwapItemClick( var button, int backpackSwapSlot, bool isRightClick )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/survival_ground_list.nut`

<a id="UIToClient_SurvivalGroundList_UpdateQuickSwapItem"></a>
### UIToClient_SurvivalGroundList_UpdateQuickSwapItem

```
void UIToClient_SurvivalGroundList_UpdateQuickSwapItem( var button, int backpackSwapSlot )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/survival_ground_list.nut`

<a id="UIToClient_SurvivalGroundListClosed"></a>
### UIToClient_SurvivalGroundListClosed

```
void UIToClient_SurvivalGroundListClosed(  )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/survival_ground_list.nut`

<a id="UIToClient_SurvivalGroundListOpened"></a>
### UIToClient_SurvivalGroundListOpened

```
void UIToClient_SurvivalGroundListOpened( var menu )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/survival_ground_list.nut`

<a id="UIVars_Init"></a>
### UIVars_Init

```
void UIVars_Init(  )
```
- kind script; VM SERVER, UI; family ui; source `scripts/vscripts/ui/ui_vars.gnut`

<a id="UM_LOCATION_BATTLEPASS"></a>
### UM_LOCATION_BATTLEPASS

```
const string UM_LOCATION_BATTLEPASS = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/_promo_data.nut`

<a id="UM_LOCATION_LEGEND_BATTLEPASS"></a>
### UM_LOCATION_LEGEND_BATTLEPASS

```
const string UM_LOCATION_LEGEND_BATTLEPASS = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/_promo_data.nut`

<a id="UM_LOCATION_NEW_PLAYER_BATTLEPASS"></a>
### UM_LOCATION_NEW_PLAYER_BATTLEPASS

```
const string UM_LOCATION_NEW_PLAYER_BATTLEPASS = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/_promo_data.nut`

<a id="UM_LOCATION_PROMO_MINI"></a>
### UM_LOCATION_PROMO_MINI

```
const string UM_LOCATION_PROMO_MINI = ""
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/_promo_data.nut`

<a id="UM_LOCATION_PROMO_UM"></a>
### UM_LOCATION_PROMO_UM

```
const string UM_LOCATION_PROMO_UM = ""
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/_promo_data.nut`

<a id="UM_LOCATION_RETURNING_PLAYER_BATTLEPASS"></a>
### UM_LOCATION_RETURNING_PLAYER_BATTLEPASS

```
const string UM_LOCATION_RETURNING_PLAYER_BATTLEPASS = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/_promo_data.nut`

<a id="UniversalMeleeInspectMenu_AttemptOpenWithOffer"></a>
### UniversalMeleeInspectMenu_AttemptOpenWithOffer

```
void UniversalMeleeInspectMenu_AttemptOpenWithOffer( GRXScriptOffer offer )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_universal_melee_inspect.nut`

<a id="UniversalMeleeInspectUIData"></a>
### UniversalMeleeInspectUIData

```
struct UniversalMeleeInspectUIData
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/menu_universal_melee_inspect.nut`

```
var currencyInfo
var purchaseButton
var disclaimerInfo
var descriptionInfo
var previousItemGrid
```

<a id="UpdateActiveMenuThink"></a>
### UpdateActiveMenuThink

```
void UpdateActiveMenuThink(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="UpdateActiveUserInfoPanels"></a>
### UpdateActiveUserInfoPanels

```
void UpdateActiveUserInfoPanels(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/userinfo.nut`

<a id="UpdateCharacter"></a>
### UpdateCharacter

```
void UpdateCharacter( ItemFlavor character )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_characters.nut`

<a id="UpdateCornerButtons"></a>
### UpdateCornerButtons

```
void UpdateCornerButtons(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="UpdateDevMenuServerState"></a>
### UpdateDevMenuServerState

```
void UpdateDevMenuServerState( bool cheatsState, bool isServerPlayer0 )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_dev.nut`

<a id="UpdateDialogFooterVisibility"></a>
### UpdateDialogFooterVisibility

```
void UpdateDialogFooterVisibility( var menu, bool isControllerModeActive )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_dialog.nut`

<a id="UpdateDisclaimer"></a>
### UpdateDisclaimer

```
void UpdateDisclaimer( var container )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_store.nut`

<a id="UpdateEventTabVisibility"></a>
### UpdateEventTabVisibility

```
void UpdateEventTabVisibility( bool isVisible )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_lobby.nut`
- Event and Season are not on the lobby strip.

<a id="UpdateFooterLabels"></a>
### UpdateFooterLabels

```
void UpdateFooterLabels(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_footer.nut`

<a id="UpdateFooterOptions"></a>
### UpdateFooterOptions

```
void UpdateFooterOptions(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_footer.nut`

<a id="UpdateGiftButtonToolTip"></a>
### UpdateGiftButtonToolTip

```
void UpdateGiftButtonToolTip( var giftButton, ItemFlavorBag price, array<bool> canAffordPremiumAndCraft, var activeDialog, int quantity, bool multipackDisclosure, bool inspectButton )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/confirm_purchase.nut`

<a id="UpdateInboxTab"></a>
### UpdateInboxTab

```
void UpdateInboxTab(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/promoUM.nut`

<a id="UpdateLoadscreenPreviewMaterial"></a>
### UpdateLoadscreenPreviewMaterial

```
void UpdateLoadscreenPreviewMaterial( var loadscreenElem, var descriptionElem, SettingsAssetGUID guid )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/panel_loadscreens.nut`

<a id="UpdateLobbyButtons"></a>
### UpdateLobbyButtons

```
void UpdateLobbyButtons(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="UpdateLootBoxButton"></a>
### UpdateLootBoxButton

```
void UpdateLootBoxButton( var button, array<ItemFlavor> specificPackFlavs = [], bool defaultToFirstSpecificPack = false )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="UpdateMatchmakingStatus"></a>
### UpdateMatchmakingStatus

```
void UpdateMatchmakingStatus(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_matchmaking_overlay.nut`

<a id="UpdateMenuBlur"></a>
### UpdateMenuBlur

```
void UpdateMenuBlur( var menu )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_menus.nut`

<a id="UpdateMenuTabs"></a>
### UpdateMenuTabs

```
void UpdateMenuTabs(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/_tabs.nut`

<a id="UpdateOpenModeSelectDialog"></a>
### UpdateOpenModeSelectDialog

```
void UpdateOpenModeSelectDialog(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/panel_gamemode_select_public.nut`

<a id="UpdatePackGiftButton"></a>
### UpdatePackGiftButton

```
void UpdatePackGiftButton( var button, bool hasAsterisk = true )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_store.nut`

<a id="UpdatePrecachedSPWeapons"></a>
### UpdatePrecachedSPWeapons

```
void UpdatePrecachedSPWeapons(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_dev.nut`

<a id="UpdatePrivateMatchMapSelectDialog"></a>
### UpdatePrivateMatchMapSelectDialog

```
void UpdatePrivateMatchMapSelectDialog(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/private_match_map_select.nut`

<a id="UpdatePromoToast"></a>
### UpdatePromoToast

```
void UpdatePromoToast(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_play.nut`

<a id="UpdateQuickSwapMenu"></a>
### UpdateQuickSwapMenu

```
void UpdateQuickSwapMenu(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_survival_quick_swap.nut`

<a id="UpdateSeasonTabVisibility"></a>
### UpdateSeasonTabVisibility

```
void UpdateSeasonTabVisibility( bool isVisible )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_lobby.nut`

<a id="UpdateSettingsButtonConfig"></a>
### UpdateSettingsButtonConfig

```
var UpdateSettingsButtonConfig( var button, SettingsButtonConfig buttonConfig )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/lobby_panel_settings.nut`

<a id="UpdateSignedInState"></a>
### UpdateSignedInState

```
void UpdateSignedInState(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_main.nut`

<a id="UpdateSurvivalGroundList"></a>
### UpdateSurvivalGroundList

```
void UpdateSurvivalGroundList( SurvivalGroundListUpdateParams params )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/survival_ground_list.nut`

<a id="UpdateSystemMenu"></a>
### UpdateSystemMenu

```
void UpdateSystemMenu(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_system.nut`

<a id="UpdateToolTipElement"></a>
### UpdateToolTipElement

```
void UpdateToolTipElement( var toolTipElement, var focusElement )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/sh_tooltips.nut`

<a id="UserInfoPanels_LevelInit"></a>
### UserInfoPanels_LevelInit

```
void UserInfoPanels_LevelInit(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/userinfo.nut`

<a id="UtilityUI_Init"></a>
### UtilityUI_Init

```
void UtilityUI_Init(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_utility.gnut`

<a id="VideoPanel_GetConVarData"></a>
### VideoPanel_GetConVarData

```
array<ConVarData> VideoPanel_GetConVarData(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/panel_video.nut`

<a id="VideoPlaySettings"></a>
### VideoPlaySettings

```
struct VideoPlaySettings
```
- kind script; VM UI; family ui; struct; source `scripts/vscripts/ui/menu_play_video.nut`

```
string video = ""
string milesAudio = ""
bool forceSubtitles = false
int skipRule = eVideoSkipRule.INSTANT
void functionref() videoCompleteFunc = null
```

<a id="ViewButtonTextFromLinkType"></a>
### ViewButtonTextFromLinkType

```
string ViewButtonTextFromLinkType( string linkType )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/dialogs/promoUM.nut`

<a id="ViewProfileAllowed"></a>
### ViewProfileAllowed

```
bool ViewProfileAllowed(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_social.nut`

<a id="WaitFrameOrUntilLevelLoaded"></a>
### WaitFrameOrUntilLevelLoaded

```
void WaitFrameOrUntilLevelLoaded(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/ui_utility.gnut`

<a id="WaitShowRewardCeremonyDialog"></a>
### WaitShowRewardCeremonyDialog

```
void WaitShowRewardCeremonyDialog( string headerText, string titleText, string descText, array<BattlePassReward> awards, bool isForBattlePass, bool isForQuest, bool noShowLow, bool playSound, bool isForRankedEvent )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/menu_reward_ceremony.nut`

<a id="WeaponStatData_GetDefaultStatForWeaponWithAttachments"></a>
### WeaponStatData_GetDefaultStatForWeaponWithAttachments

```
WeaponStatData WeaponStatData_GetDefaultStatForWeaponWithAttachments( string weaponRef, array<string> attachmentsRef, string statRef )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/sh_weapon_stat_utility.nut`

<a id="WeaponStatData_GetDefaultStatsForWeaponWithAttachments"></a>
### WeaponStatData_GetDefaultStatsForWeaponWithAttachments

```
array<WeaponStatData> WeaponStatData_GetDefaultStatsForWeaponWithAttachments( string weaponRef, array<string> attachmentsRef, array<string> statRefs )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/sh_weapon_stat_utility.nut`

<a id="WeaponStatData_GetModifiedStatsForWeaponBetweenAttachments"></a>
### WeaponStatData_GetModifiedStatsForWeaponBetweenAttachments

```
array<WeaponStatData> WeaponStatData_GetModifiedStatsForWeaponBetweenAttachments( string weaponRef, array<string> currentAttachmentsRef, array<string> newAttachmentsRef, array<string> statRefs )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/sh_weapon_stat_utility.nut`

<a id="WeaponStatData_GetStatForMod"></a>
### WeaponStatData_GetStatForMod

```
WeaponStatData WeaponStatData_GetStatForMod( entity weapon, LootData attachmentData, string statRef )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/sh_weapon_stat_utility.nut`

<a id="WeaponStatData_GetStatForWeaponBetweenAttachments"></a>
### WeaponStatData_GetStatForWeaponBetweenAttachments

```
WeaponStatData WeaponStatData_GetStatForWeaponBetweenAttachments( string weaponRef, array<string> currentAttachmentsRef, array<string> newAttachmentsRef, string statRef )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/sh_weapon_stat_utility.nut`

<a id="WeaponStatData_GetStatsDataForAttachment"></a>
### WeaponStatData_GetStatsDataForAttachment

```
array<WeaponStatData> WeaponStatData_GetStatsDataForAttachment( entity weapon, LootData newAttachmentData, bool isNewAttachmentEquipped = false )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/sh_weapon_stat_utility.nut`

<a id="WeaponStatData_GetStatsForAllMods"></a>
### WeaponStatData_GetStatsForAllMods

```
array<WeaponStatData> WeaponStatData_GetStatsForAllMods( entity weapon, array<string> statRefs = DISPLAY_STAT_VALUE_NAMES_IN_GAME )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/sh_weapon_stat_utility.nut`

<a id="WeaponStatData_GetStatsForWeaponBetweenAttachments"></a>
### WeaponStatData_GetStatsForWeaponBetweenAttachments

```
array<WeaponStatData> WeaponStatData_GetStatsForWeaponBetweenAttachments( string weaponRef, array<string> currentAttachmentsRef, array<string> newAttachmentsRef, array<string> statRefs )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/sh_weapon_stat_utility.nut`

<a id="WeaponStatData_GetStatsForWeaponWithAttachments"></a>
### WeaponStatData_GetStatsForWeaponWithAttachments

```
array<WeaponStatData> WeaponStatData_GetStatsForWeaponWithAttachments( string weaponRef, array<string> attachmentsRef, array<string> statRefs )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/sh_weapon_stat_utility.nut`

<a id="WeaponStatData_GetWeaponDamage"></a>
### WeaponStatData_GetWeaponDamage

```
float WeaponStatData_GetWeaponDamage( string weaponRef, array<string> attachmentsRef )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/sh_weapon_stat_utility.nut`

<a id="WeaponStatData_GetWeaponROF"></a>
### WeaponStatData_GetWeaponROF

```
float WeaponStatData_GetWeaponROF( string weaponRef, array<string> attachmentsRef )
```
- kind script; VM CLIENT, UI; family ui; source `scripts/vscripts/ui/sh_weapon_stat_utility.nut`

<a id="WeaponStatData_ShouldDisplayStatBars"></a>
### WeaponStatData_ShouldDisplayStatBars

```
bool WeaponStatData_ShouldDisplayStatBars(  )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/sh_weapon_stat_utility.nut`

<a id="WeaponStatData_ShouldDisplayStats"></a>
### WeaponStatData_ShouldDisplayStats

```
bool WeaponStatData_ShouldDisplayStats( LootData attachmentData )
```
- kind script; VM CLIENT; family ui; source `scripts/vscripts/ui/sh_weapon_stat_utility.nut`

<a id="WELCOME_AUDIO_EVENT"></a>
### WELCOME_AUDIO_EVENT

```
const string WELCOME_AUDIO_EVENT = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/menu_play_video.nut`

<a id="WELCOME_INT_VIDEO"></a>
### WELCOME_INT_VIDEO

```
const string WELCOME_INT_VIDEO = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/menu_play_video.nut`

<a id="WELCOME_VIDEO"></a>
### WELCOME_VIDEO

```
const string WELCOME_VIDEO = " "
```
- kind script; VM UI; family ui; const; source `scripts/vscripts/ui/menu_play_video.nut`

<a id="WinterExpress_PopulateAboutText"></a>
### WinterExpress_PopulateAboutText

```
array< featureTutorialTab > WinterExpress_PopulateAboutText(  )
```
- kind script; VM UI; family ui; source `scripts/vscripts/ui/winter_express_about.nut`
