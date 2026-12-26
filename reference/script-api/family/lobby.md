# S30 script API reference

## Family: lobby (75 entries)

<a id="AddCallback_Lobby_OnClientConnected"></a>
### AddCallback_Lobby_OnClientConnected

```
void AddCallback_Lobby_OnClientConnected( void functionref( entity ) func )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/_lobby.gnut`

<a id="AddCallback_OnPlayerAddedToLobby"></a>
### AddCallback_OnPlayerAddedToLobby

```
void AddCallback_OnPlayerAddedToLobby( void functionref( entity ) onPlayerAddedToLobbyCallback )
```
- kind script; VM CLIENT; family lobby; source `scripts/vscripts/lobby/cl_lobby.gnut`

<a id="ClearAllNewItems"></a>
### ClearAllNewItems

```
void ClearAllNewItems( entity player )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/_lobby.gnut`

<a id="ClientCallback_CancelMatchSearch"></a>
### ClientCallback_CancelMatchSearch

```
void ClientCallback_CancelMatchSearch( entity player )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/_lobby.gnut`

<a id="ClientCallback_GamemodeSelectorDismiss"></a>
### ClientCallback_GamemodeSelectorDismiss

```
void ClientCallback_GamemodeSelectorDismiss( entity player, int gamemodeSelectorIndex )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/_lobby.gnut`

<a id="ClientCallback_lastSeenPremiumCurrency"></a>
### ClientCallback_lastSeenPremiumCurrency

```
void ClientCallback_lastSeenPremiumCurrency( entity player )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/_lobby.gnut`

<a id="ClientCallback_MarkBattlePassMilestoneAsSeen"></a>
### ClientCallback_MarkBattlePassMilestoneAsSeen

```
void ClientCallback_MarkBattlePassMilestoneAsSeen( entity player, int lastMilestoneIndex )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/_lobby.gnut`

<a id="ClientCallback_MarkBattlePassPopupAsSeen"></a>
### ClientCallback_MarkBattlePassPopupAsSeen

```
void ClientCallback_MarkBattlePassPopupAsSeen( entity player, int markerLevel )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/_lobby.gnut`

<a id="ClientCallback_MarkCurrencyExpirationPopupAsSeen"></a>
### ClientCallback_MarkCurrencyExpirationPopupAsSeen

```
void ClientCallback_MarkCurrencyExpirationPopupAsSeen( entity player, int popupID )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/_lobby.gnut`

<a id="ClientCallback_MarkHeirloomShopPopupAsSeen"></a>
### ClientCallback_MarkHeirloomShopPopupAsSeen

```
void ClientCallback_MarkHeirloomShopPopupAsSeen( entity player )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/_lobby.gnut`

<a id="ClientCallback_MarkLegendTokensPopupAsSeen"></a>
### ClientCallback_MarkLegendTokensPopupAsSeen

```
void ClientCallback_MarkLegendTokensPopupAsSeen( entity player )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/_lobby.gnut`

<a id="ClientCallback_MarkQuestPopupAsSeen"></a>
### ClientCallback_MarkQuestPopupAsSeen

```
void ClientCallback_MarkQuestPopupAsSeen( entity player )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/_lobby.gnut`

<a id="ClientCallback_MarkStoryEventChallengesPopupAsSeen"></a>
### ClientCallback_MarkStoryEventChallengesPopupAsSeen

```
void ClientCallback_MarkStoryEventChallengesPopupAsSeen( entity player, int itemFlavorGuid, int challengeIndex )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/_lobby.gnut`

<a id="ClientCallback_MarkStoryEventDialoguePopupAsAttempted"></a>
### ClientCallback_MarkStoryEventDialoguePopupAsAttempted

```
void ClientCallback_MarkStoryEventDialoguePopupAsAttempted( entity player )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/_lobby.gnut`

<a id="ClientCallback_MarkStoryEventDialoguePopupAsSeen"></a>
### ClientCallback_MarkStoryEventDialoguePopupAsSeen

```
void ClientCallback_MarkStoryEventDialoguePopupAsSeen( entity player, int itemFlavorGuid, int dialogueIndex )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/_lobby.gnut`

<a id="ClientCallback_ReconnectCheckStatus"></a>
### ClientCallback_ReconnectCheckStatus

```
void ClientCallback_ReconnectCheckStatus( entity player )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/_lobby.gnut`

<a id="ClientCallback_ResetReconnectParams"></a>
### ClientCallback_ResetReconnectParams

```
void ClientCallback_ResetReconnectParams( entity player )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/_lobby.gnut`

<a id="ClientCallback_SetClubAnnouncementViewedTime"></a>
### ClientCallback_SetClubAnnouncementViewedTime

```
void ClientCallback_SetClubAnnouncementViewedTime( entity player, int lastViewedAnnouncementTime )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/_lobby.gnut`

<a id="ClientCallback_SetClubChatViewedTime"></a>
### ClientCallback_SetClubChatViewedTime

```
void ClientCallback_SetClubChatViewedTime( entity player, int lastViewedChatTime )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/_lobby.gnut`

<a id="ClientCallback_SetClubIsMember"></a>
### ClientCallback_SetClubIsMember

```
void ClientCallback_SetClubIsMember( entity player, bool isMember )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/_lobby.gnut`

<a id="ClientCallback_SetClubIsPendingApproval"></a>
### ClientCallback_SetClubIsPendingApproval

```
void ClientCallback_SetClubIsPendingApproval( entity player, bool isPendingApproval )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/_lobby.gnut`

<a id="ClientCallback_SetClubTimelineViewedTime"></a>
### ClientCallback_SetClubTimelineViewedTime

```
void ClientCallback_SetClubTimelineViewedTime( entity player, int lastViewedTimelineTime )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/_lobby.gnut`

<a id="ClientCallback_SetSeasonalHubButtonClickedSeason"></a>
### ClientCallback_SetSeasonalHubButtonClickedSeason

```
void ClientCallback_SetSeasonalHubButtonClickedSeason( entity player )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/_lobby.gnut`

<a id="ClientCallback_ValidateLoadout"></a>
### ClientCallback_ValidateLoadout

```
void ClientCallback_ValidateLoadout( entity player )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/_lobby.gnut`

<a id="ClientCallback_ViewedActiveCup"></a>
### ClientCallback_ViewedActiveCup

```
void ClientCallback_ViewedActiveCup( entity player, int cupID )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/_lobby.gnut`

<a id="ClientCallback_ViewedCupsAboutDialog"></a>
### ClientCallback_ViewedCupsAboutDialog

```
void ClientCallback_ViewedCupsAboutDialog( entity player )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/_lobby.gnut`

<a id="ClientCallback_ViewedGameSummary"></a>
### ClientCallback_ViewedGameSummary

```
void ClientCallback_ViewedGameSummary( entity player )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/_lobby.gnut`

<a id="ClientCallback_ViewedModes"></a>
### ClientCallback_ViewedModes

```
void ClientCallback_ViewedModes( entity player )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/_lobby.gnut`

<a id="ClientCallback_ViewedOrientationMatchDialog"></a>
### ClientCallback_ViewedOrientationMatchDialog

```
void ClientCallback_ViewedOrientationMatchDialog( entity player )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/_lobby.gnut`

<a id="ClientCallback_ViewingMainLobbyPage"></a>
### ClientCallback_ViewingMainLobbyPage

```
void ClientCallback_ViewingMainLobbyPage( entity player )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/_lobby.gnut`

<a id="CodeCallback_LobbyReportPlayerCustomerService"></a>
### CodeCallback_LobbyReportPlayerCustomerService

```
void CodeCallback_LobbyReportPlayerCustomerService( entity player, int hardwareID, string uid, string eaid, string reason )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/_lobby.gnut`

<a id="CodeCallback_OnPlayerMatchmakingChanged"></a>
### CodeCallback_OnPlayerMatchmakingChanged

```
void CodeCallback_OnPlayerMatchmakingChanged( entity player )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/_lobby.gnut`

<a id="DevEndLobbyCountdown"></a>
### DevEndLobbyCountdown

```
void DevEndLobbyCountdown(  )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/_lobby.gnut`
- Used by dev-only dedicated server UI:

<a id="FsLobby_SendMembers"></a>
### FsLobby_SendMembers

```
void FsLobby_SendMembers(  )
```
- kind script; VM CLIENT; family lobby; source `scripts/vscripts/lobby/cl_lobby.gnut`

<a id="GetAnyoneHere"></a>
### GetAnyoneHere

```
bool GetAnyoneHere(  )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/_lobby.gnut`

<a id="GetBothTeamsHere"></a>
### GetBothTeamsHere

```
bool GetBothTeamsHere(  )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/_lobby.gnut`

<a id="GetCurrentTimeForPersistence"></a>
### GetCurrentTimeForPersistence

```
int GetCurrentTimeForPersistence(  )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/sh_lobby.gnut`

<a id="GetFNFScheduleTimes"></a>
### GetFNFScheduleTimes

```
ScheduleTimes GetFNFScheduleTimes(  )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/_lobby.gnut`

<a id="GetMaxLobbyTeamSize"></a>
### GetMaxLobbyTeamSize

```
int GetMaxLobbyTeamSize(  )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/_lobby.gnut`

<a id="GetMinLobbyTeamSize"></a>
### GetMinLobbyTeamSize

```
int GetMinLobbyTeamSize(  )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/_lobby.gnut`

<a id="GetPrivateMatchMapForIndex"></a>
### GetPrivateMatchMapForIndex

```
string GetPrivateMatchMapForIndex( int index )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/sh_lobby.gnut`

<a id="GetPrivateMatchMapIndex"></a>
### GetPrivateMatchMapIndex

```
int GetPrivateMatchMapIndex( string mapName )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/sh_lobby.gnut`

<a id="GetPrivateMatchMaps"></a>
### GetPrivateMatchMaps

```
array<string> GetPrivateMatchMaps(  )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/sh_lobby.gnut`

<a id="GetPrivateMatchMapsForMode"></a>
### GetPrivateMatchMapsForMode

```
array<string> GetPrivateMatchMapsForMode( string modeName )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/sh_lobby.gnut`

<a id="GetPrivateMatchModeForIndex"></a>
### GetPrivateMatchModeForIndex

```
string GetPrivateMatchModeForIndex( int index )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/sh_lobby.gnut`

<a id="GetPrivateMatchModeIndex"></a>
### GetPrivateMatchModeIndex

```
int GetPrivateMatchModeIndex( string modeName )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/sh_lobby.gnut`

<a id="GetPrivateMatchModes"></a>
### GetPrivateMatchModes

```
array<string> GetPrivateMatchModes(  )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/sh_lobby.gnut`

<a id="GetPrivateMatchModesForMap"></a>
### GetPrivateMatchModesForMap

```
array<string> GetPrivateMatchModesForMap( string mapName )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/sh_lobby.gnut`

<a id="IsLobbyRefreshEnabled"></a>
### IsLobbyRefreshEnabled

```
bool IsLobbyRefreshEnabled(  )
```
- kind script; VM CLIENT, UI; family lobby; source `scripts/vscripts/lobby/sh_lobby.gnut`

<a id="IsLobbyUnhingedEnabled"></a>
### IsLobbyUnhingedEnabled

```
bool IsLobbyUnhingedEnabled(  )
```
- kind script; VM CLIENT, UI; family lobby; source `scripts/vscripts/lobby/sh_lobby.gnut`

<a id="IsTeamReady"></a>
### IsTeamReady

```
bool IsTeamReady( int teamID )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/_lobby.gnut`

<a id="Lobby_AddLocalPlayer"></a>
### Lobby_AddLocalPlayer

```
void Lobby_AddLocalPlayer(  )
```
- kind script; VM CLIENT; family lobby; source `scripts/vscripts/lobby/cl_lobby.gnut`

<a id="Lobby_Init"></a>
### Lobby_Init

```
void Lobby_Init(  )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/_lobby.gnut`

<a id="Lobby_OnClientConnectionCompleted"></a>
### Lobby_OnClientConnectionCompleted

```
void Lobby_OnClientConnectionCompleted( entity player )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/_lobby.gnut`

<a id="Lobby_OnClientConnectionStarted"></a>
### Lobby_OnClientConnectionStarted

```
void Lobby_OnClientConnectionStarted( entity player )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/_lobby.gnut`

<a id="Lobby_SetBannerSkin"></a>
### Lobby_SetBannerSkin

```
void Lobby_SetBannerSkin( string playlist )
```
- kind script; VM CLIENT; family lobby; source `scripts/vscripts/lobby/cl_lobby.gnut`

<a id="MapSettings_SupportsAI"></a>
### MapSettings_SupportsAI

```
bool MapSettings_SupportsAI( string mapName )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/sh_lobby.gnut`

<a id="MapSettings_SupportsTitans"></a>
### MapSettings_SupportsTitans

```
bool MapSettings_SupportsTitans( string mapName )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/sh_lobby.gnut`

<a id="ModeSettings_RequiresAI"></a>
### ModeSettings_RequiresAI

```
bool ModeSettings_RequiresAI( string modeName )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/sh_lobby.gnut`

<a id="ModeSettings_RequiresTitans"></a>
### ModeSettings_RequiresTitans

```
bool ModeSettings_RequiresTitans( string modeName )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/sh_lobby.gnut`

<a id="PrintFNFSchedule"></a>
### PrintFNFSchedule

```
void PrintFNFSchedule(  )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/_lobby.gnut`

<a id="PrintServerGameHistory"></a>
### PrintServerGameHistory

```
void PrintServerGameHistory(  )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/_lobby.gnut`

<a id="PRIVATE_MATCH_MAX_PARTY_SIZE"></a>
### PRIVATE_MATCH_MAX_PARTY_SIZE

```
const int PRIVATE_MATCH_MAX_PARTY_SIZE = 1
```
- kind script; VM SERVER, CLIENT, UI; family lobby; const; source `scripts/vscripts/lobby/sh_lobby.gnut`

<a id="PRIVATE_MATCH_PLAYLIST"></a>
### PRIVATE_MATCH_PLAYLIST

```
const string PRIVATE_MATCH_PLAYLIST = " "
```
- kind script; VM SERVER, CLIENT, UI; family lobby; const; source `scripts/vscripts/lobby/sh_lobby.gnut`

<a id="PrivateMatch_IsValidMapModeCombo"></a>
### PrivateMatch_IsValidMapModeCombo

```
bool PrivateMatch_IsValidMapModeCombo( string mapName, string modeName )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/sh_lobby.gnut`

<a id="ready"></a>
### ready

```
void ready(  )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/_lobby.gnut`

<a id="ServerCallback_LobbyConnectionComplete"></a>
### ServerCallback_LobbyConnectionComplete

```
void ServerCallback_LobbyConnectionComplete( bool success )
```
- kind script; VM CLIENT; family lobby; source `scripts/vscripts/lobby/cl_lobby.gnut`

<a id="SetTeamReady"></a>
### SetTeamReady

```
void SetTeamReady( int teamID, bool state )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/_lobby.gnut`

<a id="ShLobby_Init"></a>
### ShLobby_Init

```
void ShLobby_Init(  )
```
- kind script; VM CLIENT; family lobby; source `scripts/vscripts/lobby/sh_lobby.gnut`

<a id="StartCountDown"></a>
### StartCountDown

```
void StartCountDown(  )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/_lobby.gnut`

<a id="StopCountDown"></a>
### StopCountDown

```
void StopCountDown(  )
```
- kind script; VM SERVER; family lobby; source `scripts/vscripts/lobby/_lobby.gnut`

<a id="ToggleHighlightOnRadioPlayProp"></a>
### ToggleHighlightOnRadioPlayProp

```
void ToggleHighlightOnRadioPlayProp( bool focus )
```
- kind script; VM CLIENT; family lobby; source `scripts/vscripts/lobby/cl_lobby.gnut`

<a id="TRAINING_REQUIRED_BELOW_LEVEL_0_BASE"></a>
### TRAINING_REQUIRED_BELOW_LEVEL_0_BASE

```
const int TRAINING_REQUIRED_BELOW_LEVEL_0_BASE = 14
```
- kind script; VM SERVER, CLIENT, UI; family lobby; const; source `scripts/vscripts/lobby/sh_lobby.gnut`

<a id="UI_GetRewardEscapeConfirmationViewed"></a>
### UI_GetRewardEscapeConfirmationViewed

```
bool UI_GetRewardEscapeConfirmationViewed(  )
```
- kind script; VM UI; family lobby; source `scripts/vscripts/lobby/sh_lobby.gnut`

<a id="UI_SetRewardEscapeConfirmationViewed"></a>
### UI_SetRewardEscapeConfirmationViewed

```
void UI_SetRewardEscapeConfirmationViewed( bool viewed )
```
- kind script; VM UI; family lobby; source `scripts/vscripts/lobby/sh_lobby.gnut`
