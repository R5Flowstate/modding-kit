# S30 script API reference

## Family: cups (214 entries)

<a id="ClientCallback_DeleteCupEntry"></a>
### ClientCallback_DeleteCupEntry

```
void ClientCallback_DeleteCupEntry( entity player, SettingsAssetGUID cupID )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sv_cups.gnut`

<a id="ClientCallback_DeleteCupsLastMatchPlayed"></a>
### ClientCallback_DeleteCupsLastMatchPlayed

```
void ClientCallback_DeleteCupsLastMatchPlayed( entity player )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sv_cups.gnut`

<a id="ClientCallback_GetLeaderboardData"></a>
### ClientCallback_GetLeaderboardData

```
void ClientCallback_GetLeaderboardData( entity player, SettingsAssetGUID cupID, int start, int count )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sv_cups.gnut`

<a id="ClientCallback_GrantAllCupRewards"></a>
### ClientCallback_GrantAllCupRewards

```
void ClientCallback_GrantAllCupRewards( entity player, SettingsAssetGUID cupID )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sv_cups.gnut`

<a id="ClientCallback_RegisterForCup"></a>
### ClientCallback_RegisterForCup

```
void ClientCallback_RegisterForCup( entity player, SettingsAssetGUID cupID )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sv_cups.gnut`

<a id="ClientCallback_ReRollCup"></a>
### ClientCallback_ReRollCup

```
void ClientCallback_ReRollCup( entity player, SettingsAssetGUID cupID )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sv_cups.gnut`

<a id="ClientCallback_SetCupMatchHistory"></a>
### ClientCallback_SetCupMatchHistory

```
void ClientCallback_SetCupMatchHistory( entity player, SettingsAssetGUID cupID, int matchNumber, int squadPlacement )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sv_cups.gnut`
- Debug command to populate Match History with random stat data

<a id="CodeCallback_CupsGetRegisteredCupsResponse"></a>
### CodeCallback_CupsGetRegisteredCupsResponse

```
void CodeCallback_CupsGetRegisteredCupsResponse( entity player, table< SettingsAssetGUID, string > registeredCups )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sv_cups.gnut`

<a id="CodeCallback_CupsOnGetReRollCountResponse"></a>
### CodeCallback_CupsOnGetReRollCountResponse

```
void CodeCallback_CupsOnGetReRollCountResponse( SettingsAssetGUID cupID, string squadID, int reRollCount )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sv_cups.gnut`

<a id="CodeCallback_CupsOnMatchesPlayedResponse"></a>
### CodeCallback_CupsOnMatchesPlayedResponse

```
void CodeCallback_CupsOnMatchesPlayedResponse( table< string, table< string, int > > responseData )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sv_cups.gnut`

<a id="CodeCallback_CupsOnTierBoundsResponse"></a>
### CodeCallback_CupsOnTierBoundsResponse

```
void CodeCallback_CupsOnTierBoundsResponse( SettingsAssetGUID cupID, array< int > tierScoreBounds )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sv_cups.gnut`

<a id="CodeCallback_CupsOnUserRewardTiersResponse"></a>
### CodeCallback_CupsOnUserRewardTiersResponse

```
void CodeCallback_CupsOnUserRewardTiersResponse( entity player, SettingsAssetGUID cupID, int ladderPosition, array< int > rewardTiers, float percentage )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sv_cups.gnut`

<a id="CodeCallback_CupsRegistrationCallback"></a>
### CodeCallback_CupsRegistrationCallback

```
void CodeCallback_CupsRegistrationCallback( entity player, bool success, int cupID, string squadID )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sv_cups.gnut`

<a id="CodeCallback_IsCupRankedEvent"></a>
### CodeCallback_IsCupRankedEvent

```
bool CodeCallback_IsCupRankedEvent( int cupID )
```
- kind script; VM CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_ranked_event.gnut`

<a id="CodeCallback_IsRunningRankedRumble"></a>
### CodeCallback_IsRunningRankedRumble

```
bool CodeCallback_IsRunningRankedRumble(  )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sh_ranked_rumble.gnut`

<a id="CUP_INVALID_MAX_MATCH_LIMIT"></a>
### CUP_INVALID_MAX_MATCH_LIMIT

```
const int CUP_INVALID_MAX_MATCH_LIMIT = 0
```
- kind script; VM CLIENT, UI; family cups; const; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="CUP_LOCK_LEVELS"></a>
### CUP_LOCK_LEVELS

```
const int CUP_LOCK_LEVELS = 1
```
- kind script; VM SERVER, CLIENT, UI; family cups; const; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="CUP_LOCK_NO_POSITION"></a>
### CUP_LOCK_NO_POSITION

```
const int CUP_LOCK_NO_POSITION = 4
```
- kind script; VM CLIENT, UI; family cups; const; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="CUP_LOCK_NONE"></a>
### CUP_LOCK_NONE

```
const int CUP_LOCK_NONE = 0
```
- kind script; VM SERVER, CLIENT, UI; family cups; const; source `scripts/vscripts/cups/sh_cups.gnut`
- Lock Reasons

<a id="CUP_LOCK_NOT_REGISTERED"></a>
### CUP_LOCK_NOT_REGISTERED

```
const int CUP_LOCK_NOT_REGISTERED = 5
```
- kind script; VM CLIENT, UI; family cups; const; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="CUP_LOCK_ORIENTATION"></a>
### CUP_LOCK_ORIENTATION

```
const int CUP_LOCK_ORIENTATION = 2
```
- kind script; VM SERVER, CLIENT, UI; family cups; const; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="CUP_LOCK_TRAINING"></a>
### CUP_LOCK_TRAINING

```
const int CUP_LOCK_TRAINING = 3
```
- kind script; VM SERVER, CLIENT, UI; family cups; const; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="CUP_NUM_LEADERBOARDROWS"></a>
### CUP_NUM_LEADERBOARDROWS

```
const int CUP_NUM_LEADERBOARDROWS = 10
```
- kind script; VM CLIENT, UI; family cups; const; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="CUP_STATE_FINISHED"></a>
### CUP_STATE_FINISHED

```
const int CUP_STATE_FINISHED = 2
```
- kind script; VM SERVER, CLIENT, UI; family cups; const; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="CUP_STATE_IN_PROGESS"></a>
### CUP_STATE_IN_PROGESS

```
const int CUP_STATE_IN_PROGESS = 1
```
- kind script; VM SERVER, CLIENT, UI; family cups; const; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="CUP_STATE_NOT_PARTICIPATE"></a>
### CUP_STATE_NOT_PARTICIPATE

```
const int CUP_STATE_NOT_PARTICIPATE = 3
```
- kind script; VM CLIENT, UI; family cups; const; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="CUP_STATE_STARTING"></a>
### CUP_STATE_STARTING

```
const int CUP_STATE_STARTING = 0
```
- kind script; VM SERVER, CLIENT, UI; family cups; const; source `scripts/vscripts/cups/sh_cups.gnut`
- States

<a id="CUP_USE_BEST_TEN_FIELD_NAME"></a>
### CUP_USE_BEST_TEN_FIELD_NAME

```
const string CUP_USE_BEST_TEN_FIELD_NAME = " "
```
- kind script; VM CLIENT, UI; family cups; const; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="CupBakeryAssetData"></a>
### CupBakeryAssetData

```
struct CupBakeryAssetData
```
- kind script; VM CLIENT, UI; family cups; struct; source `scripts/vscripts/cups/sh_cups.gnut`; differs between VMs

```
string name
string platform
int cupID
int containerID
bool isRankedEvent
asset rankedPeriod
int hideUnixTime
int revealUnixTime
int startUnixTime
int finishUnixTime
string rewardSeq
string gameMode
int eventIndex
int squadSize
int topMatchesCount
bool isUseBestTen
bool isLimitSquadSize
CupEntryRestrictions entryRestrictions
int maximumNumberOfReRolls
ItemFlavor& reRollToken
asset reRollTokenAsset
int gracePeriodTimestamp
table<int, int> placementPoints
array<CupStatPoints> statPoints
array<CupTierData> tiers
int topPlacementCount
```

<a id="CupBakeryAssetData"></a>
### CupBakeryAssetData

```
struct CupBakeryAssetData
```
- kind script; VM SERVER; family cups; struct; source `scripts/vscripts/cups/sh_cups.gnut`; differs between VMs

```
ItemFlavor& itemFlavor
ItemFlavor& containerItemFlavor
string name
int squadSize
int numMatches
string gameModePlaylistVar
CupEntryRestrictions entryRestrictions
int maximumNumberOfReRolls
ItemFlavor& reRollToken
asset reRollTokenAsset
int gracePeriodTimestamp
table<int, int> placementPoints
array<CupStatPoints> statPoints
array<CupTierData> tiers
int topPlacementCount
```

<a id="CupContainerBakeryAssetData"></a>
### CupContainerBakeryAssetData

```
struct CupContainerBakeryAssetData
```
- kind script; VM CLIENT, UI; family cups; struct; source `scripts/vscripts/cups/sh_cups.gnut`; differs between VMs

```
bool isRankedEvent
int containerID
asset rankedPeriod
int hideUnixTime
int revealUnixTime
int startUnixTime
int finishUnixTime
string rewardSeq
string gameMode
string name
int squadSize
int topMatchesCount
bool isUseBestTen
bool isLimitSquadSize
int maximumNumberOfReRolls
ItemFlavor& reRollToken
asset reRollTokenAsset
int gracePeriodTimestamp
table<int, int> placementPoints
array<CupStatPoints> statPoints
array<asset> cupAssets
array<CupBakeryAssetData> cups
```

<a id="CupContainerBakeryAssetData"></a>
### CupContainerBakeryAssetData

```
struct CupContainerBakeryAssetData
```
- kind script; VM SERVER; family cups; struct; source `scripts/vscripts/cups/sh_cups.gnut`; differs between VMs

```
ItemFlavor& itemFlavor
string name
int squadSize
int numMatches
string gameModePlaylistVar
int maximumNumberOfReRolls
ItemFlavor& reRollToken
asset reRollTokenAsset
int gracePeriodTimestamp
table<int, int> placementPoints
array<CupStatPoints> statPoints
array<asset> cups
```

<a id="CupEntryRestrictions"></a>
### CupEntryRestrictions

```
struct CupEntryRestrictions
```
- kind script; VM SERVER, CLIENT, UI; family cups; struct; source `scripts/vscripts/cups/sh_cups.gnut`

```
bool hasMMREntryRequirement = false
int requiredMMRBucket = -1
bool hasMinLevelLimit = false
int minEntryLevel = -1
bool hasMinRankLimit = false
string minRankString = ""
int minRankScore = -1
bool hasMaxRankLimit = false
string maxRankString = ""
int maxRankScore = -1
```

<a id="CupEvent_GetCups"></a>
### CupEvent_GetCups

```
array< ItemFlavor > CupEvent_GetCups( ItemFlavor cupEvent )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="CupEvent_GetGameMode"></a>
### CupEvent_GetGameMode

```
string CupEvent_GetGameMode( ItemFlavor cupEvent )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="CupEvent_GetMatchCount"></a>
### CupEvent_GetMatchCount

```
int CupEvent_GetMatchCount( ItemFlavor cupEvent )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="CupEvent_GetRewardSequenceName"></a>
### CupEvent_GetRewardSequenceName

```
string CupEvent_GetRewardSequenceName( ItemFlavor cupEvent )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="CupEvent_GetSquadSize"></a>
### CupEvent_GetSquadSize

```
int CupEvent_GetSquadSize( ItemFlavor cupEvent )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="CupFlavor_GetCupID"></a>
### CupFlavor_GetCupID

```
SettingsAssetGUID CupFlavor_GetCupID( ItemFlavor cupItemFlavor )
```
- kind script; VM CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="CupFlavor_GetEvent"></a>
### CupFlavor_GetEvent

```
ItemFlavor CupFlavor_GetEvent( ItemFlavor cup )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="CupFlavor_GetLevelRequirement"></a>
### CupFlavor_GetLevelRequirement

```
int CupFlavor_GetLevelRequirement( ItemFlavor cup )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="CupFlavor_GetMMRBucket"></a>
### CupFlavor_GetMMRBucket

```
int CupFlavor_GetMMRBucket( ItemFlavor cup )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="CupFlavor_HasLevelRequirement"></a>
### CupFlavor_HasLevelRequirement

```
bool CupFlavor_HasLevelRequirement( ItemFlavor cup )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="CupFlavor_UseMMR"></a>
### CupFlavor_UseMMR

```
bool CupFlavor_UseMMR( ItemFlavor cup )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="CupMatchTracking"></a>
### CupMatchTracking

```
struct CupMatchTracking
```
- kind script; VM SERVER; family cups; struct; source `scripts/vscripts/cups/sv_cups.gnut`

```
int cupID
int numMembersInSquad
int previousLeaderboardPosition = 0
int numMembersEliminated = 0
int prevNumMatchesCompleted = 0
int squadPointsGained = 0
bool isEligible = true
CupMatchSummary matchSummaryData
```

<a id="CupMatchTracking_GetPlayerSummary"></a>
### CupMatchTracking_GetPlayerSummary

```
CupsPlayerMatchSummary ornull CupMatchTracking_GetPlayerSummary( CupMatchTracking matchTracking, entity player )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sv_cups.gnut`

<a id="Cups_CalculatePositionPercentageDisplay"></a>
### Cups_CalculatePositionPercentageDisplay

```
int Cups_CalculatePositionPercentageDisplay( SettingsAssetGUID cupID, CupEntry cupEntryData, int tierIndex )
```
- kind script; VM UI; family cups; source `scripts/vscripts/cups/cl_cups.gnut`

<a id="Cups_GetActiveCupForPlaylist"></a>
### Cups_GetActiveCupForPlaylist

```
ItemFlavor ornull Cups_GetActiveCupForPlaylist( string playlist, entity player )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="Cups_GetAllCupBakeryAssetData"></a>
### Cups_GetAllCupBakeryAssetData

```
table< SettingsAssetGUID, CupBakeryAssetData > Cups_GetAllCupBakeryAssetData(  )
```
- kind script; VM SERVER, CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="Cups_GetAllCupContainerBakeryAssetData"></a>
### Cups_GetAllCupContainerBakeryAssetData

```
table< SettingsAssetGUID, CupContainerBakeryAssetData > Cups_GetAllCupContainerBakeryAssetData(  )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="Cups_GetAllEvents"></a>
### Cups_GetAllEvents

```
array< ItemFlavor > Cups_GetAllEvents(  )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="Cups_GetAllUserCupData"></a>
### Cups_GetAllUserCupData

```
array< CupEntry > ornull Cups_GetAllUserCupData(  )
```
- kind script; VM CLIENT, UI; family cups; source `scripts/vscripts/cups/cl_cups.gnut`

<a id="Cups_GetAllUserCupMMRBucketData"></a>
### Cups_GetAllUserCupMMRBucketData

```
array< CupPlayerMMRBucket > ornull Cups_GetAllUserCupMMRBucketData(  )
```
- kind script; VM CLIENT, UI; family cups; source `scripts/vscripts/cups/cl_cups.gnut`

<a id="Cups_GetCupBakeryAssetDataFromGUID"></a>
### Cups_GetCupBakeryAssetDataFromGUID

```
CupBakeryAssetData Cups_GetCupBakeryAssetDataFromGUID( SettingsAssetGUID guid )
```
- kind script; VM SERVER, CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="Cups_GetCupLeaderboardData"></a>
### Cups_GetCupLeaderboardData

```
bool Cups_GetCupLeaderboardData( SettingsAssetGUID cupID, int start, int count )
```
- kind script; VM UI; family cups; source `scripts/vscripts/cups/cl_cups.gnut`

<a id="Cups_GetCupMatchTrackingDataForPlayer"></a>
### Cups_GetCupMatchTrackingDataForPlayer

```
CupMatchTracking ornull Cups_GetCupMatchTrackingDataForPlayer( entity player )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sv_cups.gnut`

<a id="Cups_GetCupPlaylistDisplayName"></a>
### Cups_GetCupPlaylistDisplayName

```
string Cups_GetCupPlaylistDisplayName( string playlistName, int timeOverride = 0 )
```
- kind script; VM UI; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="Cups_GetCupSquadIDFromSquad"></a>
### Cups_GetCupSquadIDFromSquad

```
string Cups_GetCupSquadIDFromSquad( SettingsAssetGUID cupID, array<entity> squad )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="Cups_GetCupStatLocFromStatRef"></a>
### Cups_GetCupStatLocFromStatRef

```
string Cups_GetCupStatLocFromStatRef( array<CupStatPoints> cupStatPointsArr, string statRef )
```
- kind script; VM CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="Cups_GetCurrentMenuCup"></a>
### Cups_GetCurrentMenuCup

```
CupBakeryAssetData ornull Cups_GetCurrentMenuCup(  )
```
- kind script; VM UI; family cups; source `scripts/vscripts/cups/cl_cups.gnut`

<a id="Cups_GetEligbleCup"></a>
### Cups_GetEligbleCup

```
CupBakeryAssetData ornull Cups_GetEligbleCup(  )
```
- kind script; VM UI; family cups; source `scripts/vscripts/cups/cl_cups.gnut`

<a id="Cups_GetFinishUnixTime"></a>
### Cups_GetFinishUnixTime

```
int Cups_GetFinishUnixTime( CupBakeryAssetData cupData )
```
- kind script; VM CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="Cups_GetHideUnixTime"></a>
### Cups_GetHideUnixTime

```
int Cups_GetHideUnixTime( CupBakeryAssetData cupData )
```
- kind script; VM CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="Cups_GetLatestMatchSummaryData"></a>
### Cups_GetLatestMatchSummaryData

```
LastCupMatchPlayedData ornull Cups_GetLatestMatchSummaryData( entity player )
```
- kind script; VM SERVER, CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="Cups_GetLevelRequirement"></a>
### Cups_GetLevelRequirement

```
int Cups_GetLevelRequirement( CupBakeryAssetData cupData )
```
- kind script; VM CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="Cups_GetMMRBucket"></a>
### Cups_GetMMRBucket

```
int Cups_GetMMRBucket( CupBakeryAssetData cupData )
```
- kind script; VM CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="Cups_GetNextAvailablePersistentDataSlot"></a>
### Cups_GetNextAvailablePersistentDataSlot

```
int Cups_GetNextAvailablePersistentDataSlot( entity player )
```
- kind script; VM SERVER, CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="Cups_GetPlayersFullPCupData"></a>
### Cups_GetPlayersFullPCupData

```
array<UserCupEntryData> Cups_GetPlayersFullPCupData( entity player )
```
- kind script; VM SERVER, CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="Cups_GetPlayersPCupData"></a>
### Cups_GetPlayersPCupData

```
UserCupEntryData Cups_GetPlayersPCupData( entity player, SettingsAssetGUID cupID )
```
- kind script; VM SERVER, CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="Cups_GetPlayersPDataIndexForCupID"></a>
### Cups_GetPlayersPDataIndexForCupID

```
int Cups_GetPlayersPDataIndexForCupID( entity player, SettingsAssetGUID cupID )
```
- kind script; VM SERVER, CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="Cups_GetPlayerTierDataForCup"></a>
### Cups_GetPlayerTierDataForCup

```
CupTierData ornull Cups_GetPlayerTierDataForCup( SettingsAssetGUID cupID )
```
- kind script; VM UI; family cups; source `scripts/vscripts/cups/cl_cups.gnut`

<a id="Cups_GetPlayerTierIndexForCup"></a>
### Cups_GetPlayerTierIndexForCup

```
int Cups_GetPlayerTierIndexForCup( SettingsAssetGUID cupID )
```
- kind script; VM UI; family cups; source `scripts/vscripts/cups/cl_cups.gnut`

<a id="Cups_GetPointsForPlacement"></a>
### Cups_GetPointsForPlacement

```
int Cups_GetPointsForPlacement( CupBakeryAssetData cup, int placement )
```
- kind script; VM SERVER, CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="Cups_GetProperTabTitleName"></a>
### Cups_GetProperTabTitleName

```
string Cups_GetProperTabTitleName(  )
```
- kind script; VM UI; family cups; source `scripts/vscripts/cups/cl_cups.gnut`

<a id="Cups_GetRevealedCupForPlaylist"></a>
### Cups_GetRevealedCupForPlaylist

```
CupBakeryAssetData ornull Cups_GetRevealedCupForPlaylist( string playlist, entity player )
```
- kind script; VM CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="Cups_GetRevealUnixTime"></a>
### Cups_GetRevealUnixTime

```
int Cups_GetRevealUnixTime( CupBakeryAssetData cupData )
```
- kind script; VM CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="Cups_GetRewardSequenceName"></a>
### Cups_GetRewardSequenceName

```
string Cups_GetRewardSequenceName( CupBakeryAssetData cupData )
```
- kind script; VM CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="Cups_GetSquadCupData"></a>
### Cups_GetSquadCupData

```
CupEntry ornull Cups_GetSquadCupData( SettingsAssetGUID cupID )
```
- kind script; VM CLIENT, UI; family cups; source `scripts/vscripts/cups/cl_cups.gnut`

<a id="Cups_GetStartUnixTime"></a>
### Cups_GetStartUnixTime

```
int Cups_GetStartUnixTime( CupBakeryAssetData cupData )
```
- kind script; VM CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="Cups_GetUserCupMMRBucketForContainer"></a>
### Cups_GetUserCupMMRBucketForContainer

```
int Cups_GetUserCupMMRBucketForContainer( SettingsAssetGUID containerID )
```
- kind script; VM CLIENT, UI; family cups; source `scripts/vscripts/cups/cl_cups.gnut`

<a id="Cups_GetVisibleContainerIDs"></a>
### Cups_GetVisibleContainerIDs

```
array< SettingsAssetGUID > Cups_GetVisibleContainerIDs(  )
```
- kind script; VM CLIENT, UI; family cups; source `scripts/vscripts/cups/cl_cups.gnut`

<a id="Cups_GetVisibleCupIDsFromBakery"></a>
### Cups_GetVisibleCupIDsFromBakery

```
array< SettingsAssetGUID > Cups_GetVisibleCupIDsFromBakery(  )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="Cups_HasFinished"></a>
### Cups_HasFinished

```
bool Cups_HasFinished( CupBakeryAssetData cupData, int t )
```
- kind script; VM CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="Cups_HasGracePeriodEndedForCup"></a>
### Cups_HasGracePeriodEndedForCup

```
bool Cups_HasGracePeriodEndedForCup( SettingsAssetGUID cupID )
```
- kind script; VM SERVER, CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="Cups_HasLevelRequirement"></a>
### Cups_HasLevelRequirement

```
bool Cups_HasLevelRequirement( CupBakeryAssetData cupData )
```
- kind script; VM CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="Cups_HasParticipated"></a>
### Cups_HasParticipated

```
bool Cups_HasParticipated( CupBakeryAssetData cupData )
```
- kind script; VM UI; family cups; source `scripts/vscripts/cups/cl_cups.gnut`

<a id="Cups_HasStarted"></a>
### Cups_HasStarted

```
bool Cups_HasStarted( CupBakeryAssetData cupData, int t )
```
- kind script; VM CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="Cups_InsertRewardToBag"></a>
### Cups_InsertRewardToBag

```
void Cups_InsertRewardToBag( entity player, table< ItemFlavor, int > bagContents, CupBakeryAssetData cupData, int rewardTier )
```
- kind script; VM CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="Cups_IsActive"></a>
### Cups_IsActive

```
bool Cups_IsActive( CupBakeryAssetData cupData, int t )
```
- kind script; VM CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="Cups_IsCrossplay"></a>
### Cups_IsCrossplay

```
bool Cups_IsCrossplay( entity player )
```
- kind script; VM CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="Cups_IsCupActive"></a>
### Cups_IsCupActive

```
bool Cups_IsCupActive( SettingsAssetGUID cupID )
```
- kind script; VM SERVER, CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="Cups_IsCupForLatestMatchActive"></a>
### Cups_IsCupForLatestMatchActive

```
bool Cups_IsCupForLatestMatchActive( entity player )
```
- kind script; VM SERVER, CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="Cups_IsCupGameMode"></a>
### Cups_IsCupGameMode

```
bool Cups_IsCupGameMode( CupBakeryAssetData cupData, string playlist )
```
- kind script; VM CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_cups.gnut`; differs between VMs

<a id="Cups_IsCupGameMode"></a>
### Cups_IsCupGameMode

```
bool Cups_IsCupGameMode( SettingsAssetGUID cupID )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sh_cups.gnut`; differs between VMs

<a id="Cups_IsCupIDUseBestTen"></a>
### Cups_IsCupIDUseBestTen

```
bool Cups_IsCupIDUseBestTen( SettingsAssetGUID cupID )
```
- kind script; VM CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="Cups_IsCupMatchPlayerPlatform"></a>
### Cups_IsCupMatchPlayerPlatform

```
bool Cups_IsCupMatchPlayerPlatform( CupBakeryAssetData cupData, entity player )
```
- kind script; VM CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="Cups_IsCupUseBestTen"></a>
### Cups_IsCupUseBestTen

```
bool Cups_IsCupUseBestTen( CupBakeryAssetData cupData )
```
- kind script; VM CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="Cups_IsCupVisible"></a>
### Cups_IsCupVisible

```
bool Cups_IsCupVisible( SettingsAssetGUID cupID )
```
- kind script; VM SERVER, CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="Cups_IsCurrentSelectedPlaylistACupGame"></a>
### Cups_IsCurrentSelectedPlaylistACupGame

```
SettingsAssetGUID ornull Cups_IsCurrentSelectedPlaylistACupGame(  )
```
- kind script; VM UI; family cups; source `scripts/vscripts/cups/cl_cups.gnut`

<a id="Cups_IsInitialized"></a>
### Cups_IsInitialized

```
bool Cups_IsInitialized(  )
```
- kind script; VM CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="Cups_IsLimitSquadSize"></a>
### Cups_IsLimitSquadSize

```
bool Cups_IsLimitSquadSize( CupBakeryAssetData cupData )
```
- kind script; VM CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="Cups_IsMatchValidForCups"></a>
### Cups_IsMatchValidForCups

```
bool Cups_IsMatchValidForCups(  )
```
- kind script; VM SERVER, CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="Cups_IsRevealed"></a>
### Cups_IsRevealed

```
bool Cups_IsRevealed( CupBakeryAssetData cupData, int t )
```
- kind script; VM CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="Cups_IsValidCupID"></a>
### Cups_IsValidCupID

```
bool Cups_IsValidCupID( SettingsAssetGUID cupID )
```
- kind script; VM SERVER, CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="Cups_IsVisible"></a>
### Cups_IsVisible

```
bool Cups_IsVisible( CupBakeryAssetData cupData, int t )
```
- kind script; VM CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="Cups_OnClientConnectedToLobby"></a>
### Cups_OnClientConnectedToLobby

```
void Cups_OnClientConnectedToLobby( entity player )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sv_cups.gnut`

<a id="Cups_OnParseAllContainersComplete"></a>
### Cups_OnParseAllContainersComplete

```
void Cups_OnParseAllContainersComplete(  )
```
- kind script; VM CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="Cups_OnPlayerMatchParticipationEnded"></a>
### Cups_OnPlayerMatchParticipationEnded

```
void Cups_OnPlayerMatchParticipationEnded( entity player )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sv_cups.gnut`

<a id="Cups_Register_OnGetReRollCount_Callback"></a>
### Cups_Register_OnGetReRollCount_Callback

```
void Cups_Register_OnGetReRollCount_Callback( bool functionref(SettingsAssetGUID , string , int ) callback )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sv_cups.gnut`

<a id="Cups_RegisterForCup"></a>
### Cups_RegisterForCup

```
bool Cups_RegisterForCup( SettingsAssetGUID cupID )
```
- kind script; VM UI; family cups; source `scripts/vscripts/cups/cl_cups.gnut`

<a id="Cups_RegisterOnLeaderboardChangedCallback"></a>
### Cups_RegisterOnLeaderboardChangedCallback

```
void Cups_RegisterOnLeaderboardChangedCallback( void functionref(SettingsAssetGUID, int, array<CupLeaderboardEntry>) callbackFunc )
```
- kind script; VM UI; family cups; source `scripts/vscripts/cups/cl_cups.gnut`

<a id="Cups_RegisterOnServerMessageRecievedCallback"></a>
### Cups_RegisterOnServerMessageRecievedCallback

```
void Cups_RegisterOnServerMessageRecievedCallback( int messageType, void functionref( SettingsAssetGUID, string ) callback )
```
- kind script; VM UI; family cups; source `scripts/vscripts/cups/cl_cups.gnut`

<a id="Cups_RequireUpdateLeaderboard"></a>
### Cups_RequireUpdateLeaderboard

```
void Cups_RequireUpdateLeaderboard(  )
```
- kind script; VM UI; family cups; source `scripts/vscripts/cups/cl_cups.gnut`

<a id="Cups_SafeGetCupBakeryAssetDataFromGUID"></a>
### Cups_SafeGetCupBakeryAssetDataFromGUID

```
CupBakeryAssetData ornull Cups_SafeGetCupBakeryAssetDataFromGUID( SettingsAssetGUID guid )
```
- kind script; VM CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="Cups_ServerRegisterForCup"></a>
### Cups_ServerRegisterForCup

```
void Cups_ServerRegisterForCup( entity player, SettingsAssetGUID cupID )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sv_cups.gnut`

<a id="Cups_SetCurrentMenuCup"></a>
### Cups_SetCurrentMenuCup

```
void Cups_SetCurrentMenuCup( int cupID )
```
- kind script; VM UI; family cups; source `scripts/vscripts/cups/cl_cups.gnut`

<a id="Cups_ShouldGetRewards"></a>
### Cups_ShouldGetRewards

```
bool Cups_ShouldGetRewards( CupBakeryAssetData cupData )
```
- kind script; VM UI; family cups; source `scripts/vscripts/cups/cl_cups.gnut`

<a id="Cups_ShowCupSummary"></a>
### Cups_ShowCupSummary

```
bool Cups_ShowCupSummary(  )
```
- kind script; VM CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="Cups_UnRegister_OnGetReRollCount_Callback"></a>
### Cups_UnRegister_OnGetReRollCount_Callback

```
void Cups_UnRegister_OnGetReRollCount_Callback( bool functionref(SettingsAssetGUID , string , int ) callback )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sv_cups.gnut`

<a id="Cups_UnRegisterOnLeaderboardChangedCallback"></a>
### Cups_UnRegisterOnLeaderboardChangedCallback

```
void Cups_UnRegisterOnLeaderboardChangedCallback( void functionref(SettingsAssetGUID, int, array<CupLeaderboardEntry>) callbackFunc )
```
- kind script; VM UI; family cups; source `scripts/vscripts/cups/cl_cups.gnut`

<a id="Cups_UnRegisterOnServerMessageRecievedCallback"></a>
### Cups_UnRegisterOnServerMessageRecievedCallback

```
void Cups_UnRegisterOnServerMessageRecievedCallback( int messageType, void functionref( SettingsAssetGUID, string ) callback )
```
- kind script; VM UI; family cups; source `scripts/vscripts/cups/cl_cups.gnut`

<a id="Cups_UseMMR"></a>
### Cups_UseMMR

```
bool Cups_UseMMR( CupBakeryAssetData cupData )
```
- kind script; VM CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="Cups_WaitForResponse"></a>
### Cups_WaitForResponse

```
UserFullCupData Cups_WaitForResponse(  )
```
- kind script; VM UI; family cups; source `scripts/vscripts/cups/cl_cups.gnut`

<a id="CupStatPoints"></a>
### CupStatPoints

```
struct CupStatPoints
```
- kind script; VM CLIENT, UI; family cups; struct; source `scripts/vscripts/cups/sh_cups.gnut`; differs between VMs

```
string statRef
string statLoc
string statLocLong
float pointsRate
bool hasStatLimit
int statLimit
```

<a id="CupStatPoints"></a>
### CupStatPoints

```
struct CupStatPoints
```
- kind script; VM SERVER; family cups; struct; source `scripts/vscripts/cups/sh_cups.gnut`; differs between VMs

```
string statRef
string statDescription
float pointsRate
bool hasStatLimit
int statLimit
```

<a id="eCupPlatform"></a>
### eCupPlatform

```
enum eCupPlatform
```
- kind script; VM CLIENT, UI; family cups; enum; source `scripts/vscripts/cups/sh_cups.gnut`

```
PLATFORM_PC
PLATFORM_PS
PLATFORM_NX
PLATFORM_XB
COUNT
```

<a id="eCupSquadEligibility"></a>
### eCupSquadEligibility

```
enum eCupSquadEligibility
```
- kind script; VM SERVER, CLIENT, UI; family cups; enum; source `scripts/vscripts/cups/sh_cups.gnut`

```
ELIGIBLE
INVALID_SQUAD_SIZE
INVALID_PLAYER_LEVEL
INVALID_RANK_SCORE
CUP_NOT_ACTIVE
PLAYER_DATA_UNAVAILABLE
INVALID_MMR_BUCKET
CROSSPLAY_DISABLED
_count_
```

<a id="eCupTierType"></a>
### eCupTierType

```
enum eCupTierType
```
- kind script; VM SERVER, CLIENT, UI; family cups; enum; source `scripts/vscripts/cups/sh_cups.gnut`
- Keep this up-to-date with the equvalent in lib/cups.php

```
ABSOLUTE = 0
PERCENTILE = 1
COUNT
```

<a id="eLeaderboardState"></a>
### eLeaderboardState

```
enum eLeaderboardState
```
- kind script; VM CLIENT, UI; family cups; enum; source `scripts/vscripts/cups/sh_cups.gnut`

```
INVALID = -1
NO_DATA = 0
AVAILABLE = 1
```

<a id="eRankedRumbleState"></a>
### eRankedRumbleState

```
enum eRankedRumbleState
```
- kind script; VM CLIENT, UI; family cups; enum; source `scripts/vscripts/cups/sh_ranked_event.gnut`

```
DEACTIVATED = -1
INACTIVE
COMING_SOON
LOCKED
ACTIVE
FINISH
CROSSPLAY_DISABLED
```

<a id="INVALID_CUPID"></a>
### INVALID_CUPID

```
const int INVALID_CUPID = -1
```
- kind script; VM CLIENT, UI; family cups; const; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="LastCupMatchPlayedData"></a>
### LastCupMatchPlayedData

```
struct LastCupMatchPlayedData
```
- kind script; VM SERVER, CLIENT, UI; family cups; struct; source `scripts/vscripts/cups/sh_cups.gnut`

```
SettingsAssetGUID cupID
int matchNum
```

<a id="LIMIT_SQUAD_SIZE_FIELD_NAME"></a>
### LIMIT_SQUAD_SIZE_FIELD_NAME

```
const string LIMIT_SQUAD_SIZE_FIELD_NAME = " "
```
- kind script; VM CLIENT, UI; family cups; const; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="MAX_RANKED_EVENT_SCORE"></a>
### MAX_RANKED_EVENT_SCORE

```
const int MAX_RANKED_EVENT_SCORE = 1000000
```
- kind script; VM CLIENT, UI; family cups; const; source `scripts/vscripts/cups/sh_ranked_event.gnut`

<a id="MICRO_EVENT_CONVAR"></a>
### MICRO_EVENT_CONVAR

```
const string MICRO_EVENT_CONVAR = " "
```
- kind script; VM CLIENT, UI; family cups; const; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="PLATFORM_MAP"></a>
### PLATFORM_MAP

```
const table< string, int > PLATFORM_MAP = {
```
- kind script; VM CLIENT, UI; family cups; const; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="RANKED_EVENT_CONVAR"></a>
### RANKED_EVENT_CONVAR

```
const string RANKED_EVENT_CONVAR = " "
```
- kind script; VM CLIENT, UI; family cups; const; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="RANKED_EVENT_ENTRY_COST_DISABLED"></a>
### RANKED_EVENT_ENTRY_COST_DISABLED

```
const string RANKED_EVENT_ENTRY_COST_DISABLED = " "
```
- kind script; VM CLIENT, UI; family cups; const; source `scripts/vscripts/cups/sh_ranked_event.gnut`

<a id="RANKED_EVENT_FIELD_NAME"></a>
### RANKED_EVENT_FIELD_NAME

```
const string RANKED_EVENT_FIELD_NAME = " "
```
- kind script; VM CLIENT, UI; family cups; const; source `scripts/vscripts/cups/sh_ranked_event.gnut`

<a id="RANKED_EVENT_LEADERBOARD_HARD_PICK_CONVAR"></a>
### RANKED_EVENT_LEADERBOARD_HARD_PICK_CONVAR

```
const string RANKED_EVENT_LEADERBOARD_HARD_PICK_CONVAR = " "
```
- kind script; VM CLIENT, UI; family cups; const; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="RANKED_EVENT_LOSS_FORGIVENESS_DISABLED"></a>
### RANKED_EVENT_LOSS_FORGIVENESS_DISABLED

```
const string RANKED_EVENT_LOSS_FORGIVENESS_DISABLED = " "
```
- kind script; VM CLIENT, UI; family cups; const; source `scripts/vscripts/cups/sh_ranked_event.gnut`

<a id="RANKED_EVENT_PDEF_LAST_GRANTED_TRAIL_PERIOD"></a>
### RANKED_EVENT_PDEF_LAST_GRANTED_TRAIL_PERIOD

```
const string RANKED_EVENT_PDEF_LAST_GRANTED_TRAIL_PERIOD = " "
```
- kind script; VM CLIENT, UI; family cups; const; source `scripts/vscripts/cups/sh_ranked_event.gnut`

<a id="RANKED_EVENT_PDEF_LAST_SEEN_TRAIL_PERIOD"></a>
### RANKED_EVENT_PDEF_LAST_SEEN_TRAIL_PERIOD

```
const string RANKED_EVENT_PDEF_LAST_SEEN_TRAIL_PERIOD = " "
```
- kind script; VM CLIENT, UI; family cups; const; source `scripts/vscripts/cups/sh_ranked_event.gnut`

<a id="RANKED_EVENT_TRAIL_REWARD_CONVAR"></a>
### RANKED_EVENT_TRAIL_REWARD_CONVAR

```
const string RANKED_EVENT_TRAIL_REWARD_CONVAR = " "
```
- kind script; VM CLIENT, UI; family cups; const; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="RANKED_PLAYLIST_VAR"></a>
### RANKED_PLAYLIST_VAR

```
const string RANKED_PLAYLIST_VAR = " "
```
- kind script; VM SERVER; family cups; const; source `scripts/vscripts/cups/sh_ranked_rumble.gnut`

<a id="RANKED_RUMBLE_CONVAR"></a>
### RANKED_RUMBLE_CONVAR

```
const string RANKED_RUMBLE_CONVAR = " "
```
- kind script; VM SERVER; family cups; const; source `scripts/vscripts/cups/sh_ranked_rumble.gnut`

<a id="RANKED_RUMBLE_DEBUG"></a>
### RANKED_RUMBLE_DEBUG

```
const bool RANKED_RUMBLE_DEBUG = true
```
- kind script; VM SERVER; family cups; const; source `scripts/vscripts/cups/sh_ranked_rumble.gnut`

<a id="RANKED_RUMBLE_FIELD_NAME"></a>
### RANKED_RUMBLE_FIELD_NAME

```
const string RANKED_RUMBLE_FIELD_NAME = " "
```
- kind script; VM SERVER; family cups; const; source `scripts/vscripts/cups/sh_ranked_rumble.gnut`

<a id="RANKED_RUMBLE_TUTORIAL_MARK_PERSISTENT_KEY"></a>
### RANKED_RUMBLE_TUTORIAL_MARK_PERSISTENT_KEY

```
const string RANKED_RUMBLE_TUTORIAL_MARK_PERSISTENT_KEY = " "
```
- kind script; VM SERVER; family cups; const; source `scripts/vscripts/cups/sh_ranked_rumble.gnut`

<a id="RankedEvent_DoesLocalPlayerHaveRankedAccess"></a>
### RankedEvent_DoesLocalPlayerHaveRankedAccess

```
bool RankedEvent_DoesLocalPlayerHaveRankedAccess(  )
```
- kind script; VM CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_ranked_event.gnut`

<a id="RankedEvent_GetActiveCup"></a>
### RankedEvent_GetActiveCup

```
CupBakeryAssetData ornull RankedEvent_GetActiveCup( entity player )
```
- kind script; VM CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_ranked_event.gnut`

<a id="RankedEvent_GetBonusesPoints"></a>
### RankedEvent_GetBonusesPoints

```
int RankedEvent_GetBonusesPoints( RankLadderPointsBreakdown pointsBreakdown )
```
- kind script; VM UI; family cups; source `scripts/vscripts/cups/sh_ranked_event.gnut`

<a id="RankedEvent_GetCombatPoints"></a>
### RankedEvent_GetCombatPoints

```
int RankedEvent_GetCombatPoints( RankLadderPointsBreakdown pointsBreakdown )
```
- kind script; VM UI; family cups; source `scripts/vscripts/cups/sh_ranked_event.gnut`

<a id="RankedEvent_GetCupStatLocFromStatRef"></a>
### RankedEvent_GetCupStatLocFromStatRef

```
string RankedEvent_GetCupStatLocFromStatRef( string statRef )
```
- kind script; VM CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_ranked_event.gnut`

<a id="RankedEvent_GetEventIndex"></a>
### RankedEvent_GetEventIndex

```
int RankedEvent_GetEventIndex( SettingsAssetGUID cupID )
```
- kind script; VM CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_ranked_event.gnut`

<a id="RankedEvent_GetLeaderboardHardPickTime"></a>
### RankedEvent_GetLeaderboardHardPickTime

```
int RankedEvent_GetLeaderboardHardPickTime( CupBakeryAssetData cupData )
```
- kind script; VM CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_ranked_event.gnut`

<a id="RankedEvent_GetMatchPlacementPoints"></a>
### RankedEvent_GetMatchPlacementPoints

```
int RankedEvent_GetMatchPlacementPoints( RankLadderPointsBreakdown pointsBreakdown )
```
- kind script; VM UI; family cups; source `scripts/vscripts/cups/sh_ranked_event.gnut`

<a id="RankedEvent_GetNextRevealedCup"></a>
### RankedEvent_GetNextRevealedCup

```
CupBakeryAssetData ornull RankedEvent_GetNextRevealedCup( entity player )
```
- kind script; VM CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_ranked_event.gnut`

<a id="RankedEvent_GetRankedPeriodChampionGoalValue"></a>
### RankedEvent_GetRankedPeriodChampionGoalValue

```
int RankedEvent_GetRankedPeriodChampionGoalValue( ItemFlavor rankedPeriodFlav )
```
- kind script; VM CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_ranked_event.gnut`

<a id="RankedEvent_GetRevealedCup"></a>
### RankedEvent_GetRevealedCup

```
CupBakeryAssetData ornull RankedEvent_GetRevealedCup( entity player )
```
- kind script; VM CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_ranked_event.gnut`

<a id="RankedEvent_GetRumbleRankedState"></a>
### RankedEvent_GetRumbleRankedState

```
int RankedEvent_GetRumbleRankedState(  )
```
- kind script; VM CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_ranked_event.gnut`

<a id="RankedEvent_GetWeekNumber"></a>
### RankedEvent_GetWeekNumber

```
int RankedEvent_GetWeekNumber( SettingsAssetGUID cupID )
```
- kind script; VM CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_ranked_event.gnut`

<a id="RankedEvent_HandleLeaderboardData"></a>
### RankedEvent_HandleLeaderboardData

```
table< int, array<CupLeaderboardEntry> > RankedEvent_HandleLeaderboardData( SettingsAssetGUID cupID, array<CupLeaderboardEntry> rawEntries )
```
- kind script; VM UI; family cups; source `scripts/vscripts/cups/sh_ranked_event.gnut`

<a id="RankedEvent_Init"></a>
### RankedEvent_Init

```
void RankedEvent_Init(  )
```
- kind script; VM CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_ranked_event.gnut`

<a id="RankedEvent_IsCupIDRankedEvent"></a>
### RankedEvent_IsCupIDRankedEvent

```
bool RankedEvent_IsCupIDRankedEvent( SettingsAssetGUID cupID )
```
- kind script; VM CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_ranked_event.gnut`

<a id="RankedEvent_IsCupRankedEvent"></a>
### RankedEvent_IsCupRankedEvent

```
bool RankedEvent_IsCupRankedEvent( CupBakeryAssetData cupData )
```
- kind script; VM CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_ranked_event.gnut`

<a id="RankedEvent_IsLastMatchRankedEvent"></a>
### RankedEvent_IsLastMatchRankedEvent

```
bool RankedEvent_IsLastMatchRankedEvent(  )
```
- kind script; VM CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_ranked_event.gnut`

<a id="RankedEvent_LoadLPBreakdownFromStatInformation"></a>
### RankedEvent_LoadLPBreakdownFromStatInformation

```
void RankedEvent_LoadLPBreakdownFromStatInformation( RankLadderPointsBreakdown breakdown, array<CupsMatchStatInformation> statInformation )
```
- kind script; VM CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_ranked_event.gnut`

<a id="RankedEvent_OpenChampionRewardPopup"></a>
### RankedEvent_OpenChampionRewardPopup

```
void RankedEvent_OpenChampionRewardPopup(  )
```
- kind script; VM UI; family cups; source `scripts/vscripts/cups/sh_ranked_event.gnut`

<a id="RankedEvent_OpenRankedEventEndPopup"></a>
### RankedEvent_OpenRankedEventEndPopup

```
void RankedEvent_OpenRankedEventEndPopup(  )
```
- kind script; VM UI; family cups; source `scripts/vscripts/cups/sh_ranked_event.gnut`

<a id="RankedEvent_SetContainerIndex"></a>
### RankedEvent_SetContainerIndex

```
void RankedEvent_SetContainerIndex( table< SettingsAssetGUID, CupContainerBakeryAssetData > cupContainers )
```
- kind script; VM CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_ranked_event.gnut`

<a id="RankedEvent_ShouldShowChampionRewardPopup"></a>
### RankedEvent_ShouldShowChampionRewardPopup

```
bool RankedEvent_ShouldShowChampionRewardPopup(  )
```
- kind script; VM UI; family cups; source `scripts/vscripts/cups/sh_ranked_event.gnut`

<a id="RankedEvent_ShouldShowRankedEventEndPopup"></a>
### RankedEvent_ShouldShowRankedEventEndPopup

```
bool RankedEvent_ShouldShowRankedEventEndPopup(  )
```
- kind script; VM UI; family cups; source `scripts/vscripts/cups/sh_ranked_event.gnut`

<a id="RankedRumble_BadgeTierHasSet"></a>
### RankedRumble_BadgeTierHasSet

```
bool RankedRumble_BadgeTierHasSet( entity player, ItemFlavor cupContainerItemFlavor )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sh_ranked_rumble.gnut`

<a id="RankedRumble_CheckAutoEnroll"></a>
### RankedRumble_CheckAutoEnroll

```
void RankedRumble_CheckAutoEnroll( entity player )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sh_ranked_rumble.gnut`

<a id="RankedRumble_CheckLadderPosition"></a>
### RankedRumble_CheckLadderPosition

```
void RankedRumble_CheckLadderPosition( entity player )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sh_ranked_rumble.gnut`

<a id="RankedRumble_CombineBadgeTier"></a>
### RankedRumble_CombineBadgeTier

```
int RankedRumble_CombineBadgeTier( int rankedTier, int topX, int placement )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sh_ranked_rumble.gnut`

<a id="RankedRumble_CurrentRankedRumbleGUID"></a>
### RankedRumble_CurrentRankedRumbleGUID

```
SettingsAssetGUID RankedRumble_CurrentRankedRumbleGUID(  )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sh_ranked_rumble.gnut`

<a id="RankedRumble_CurrentRankedRumbleTimestampRange"></a>
### RankedRumble_CurrentRankedRumbleTimestampRange

```
TimestampRange ornull RankedRumble_CurrentRankedRumbleTimestampRange(  )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sh_ranked_rumble.gnut`

<a id="RankedRumble_FillCupsToContainer"></a>
### RankedRumble_FillCupsToContainer

```
void RankedRumble_FillCupsToContainer(  )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sh_ranked_rumble.gnut`

<a id="RankedRumble_GetBadge"></a>
### RankedRumble_GetBadge

```
ItemFlavor ornull RankedRumble_GetBadge( ItemFlavor cupContainerItemFlavor )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sh_ranked_rumble.gnut`

<a id="RankedRumble_GetContainerInfo"></a>
### RankedRumble_GetContainerInfo

```
RankedRumbleContainerInfo RankedRumble_GetContainerInfo( ItemFlavor containerItemFlavor )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sh_ranked_rumble.gnut`

<a id="RankedRumble_GetCupRankedTier"></a>
### RankedRumble_GetCupRankedTier

```
int RankedRumble_GetCupRankedTier( SettingsAssetGUID cupID )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sh_ranked_rumble.gnut`

<a id="RankedRumble_GetCurrentRankedCup"></a>
### RankedRumble_GetCurrentRankedCup

```
SettingsAssetGUID RankedRumble_GetCurrentRankedCup( entity player )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sh_ranked_rumble.gnut`

<a id="RankedRumble_GetHighestRankedScoreAndPositionAcrossPlatforms"></a>
### RankedRumble_GetHighestRankedScoreAndPositionAcrossPlatforms

```
table RankedRumble_GetHighestRankedScoreAndPositionAcrossPlatforms( entity player, bool serverRequirePosition = true )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sh_ranked_rumble.gnut`

<a id="RankedRumble_GetPlayerHistoricalRankedTier"></a>
### RankedRumble_GetPlayerHistoricalRankedTier

```
SharedRankedTierData RankedRumble_GetPlayerHistoricalRankedTier( CupBakeryAssetData cupData, ItemFlavor rankedPeriod )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sh_ranked_rumble.gnut`

<a id="RankedRumble_GetRankedCupFromContainer"></a>
### RankedRumble_GetRankedCupFromContainer

```
SettingsAssetGUID RankedRumble_GetRankedCupFromContainer( entity player, SettingsAssetGUID rankedRumbleContainer )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sh_ranked_rumble.gnut`

<a id="RankedRumble_IsContainerRankedRumble"></a>
### RankedRumble_IsContainerRankedRumble

```
bool RankedRumble_IsContainerRankedRumble( ItemFlavor cupContainerItemFlavor )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sh_ranked_rumble.gnut`

<a id="RankedRumble_IsCupIDRankedRumble"></a>
### RankedRumble_IsCupIDRankedRumble

```
bool RankedRumble_IsCupIDRankedRumble( SettingsAssetGUID cupID )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sh_ranked_rumble.gnut`

<a id="RankedRumble_IsCupMatchPlayerPlatform"></a>
### RankedRumble_IsCupMatchPlayerPlatform

```
bool RankedRumble_IsCupMatchPlayerPlatform( int cupID, entity player )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sh_ranked_rumble.gnut`

<a id="RankedRumble_IsCupMatchPlayerRank"></a>
### RankedRumble_IsCupMatchPlayerRank

```
bool RankedRumble_IsCupMatchPlayerRank( int cupID, entity player )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sh_ranked_rumble.gnut`

<a id="RankedRumble_IsCupRankedRumble"></a>
### RankedRumble_IsCupRankedRumble

```
bool RankedRumble_IsCupRankedRumble( ItemFlavor cupContainerItemFlavor )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sh_ranked_rumble.gnut`

<a id="RankedRumble_IsLatestGameRankedRumble"></a>
### RankedRumble_IsLatestGameRankedRumble

```
bool RankedRumble_IsLatestGameRankedRumble( entity player )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sh_ranked_rumble.gnut`

<a id="RankedRumble_IsRankedRumblePlaylist"></a>
### RankedRumble_IsRankedRumblePlaylist

```
bool RankedRumble_IsRankedRumblePlaylist( string playlistName )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sh_ranked_rumble.gnut`

<a id="RankedRumble_IsRegisteredRankedRumble"></a>
### RankedRumble_IsRegisteredRankedRumble

```
bool RankedRumble_IsRegisteredRankedRumble( entity player )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sh_ranked_rumble.gnut`

<a id="RankedRumble_IsRunningRankedRumble"></a>
### RankedRumble_IsRunningRankedRumble

```
bool RankedRumble_IsRunningRankedRumble(  )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sh_ranked_rumble.gnut`

<a id="RankedRumble_IsRunningRankedRumbleCached"></a>
### RankedRumble_IsRunningRankedRumbleCached

```
bool RankedRumble_IsRunningRankedRumbleCached( entity player )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sh_ranked_rumble.gnut`

<a id="RankedRumble_ParseBadgeFromCupContainer"></a>
### RankedRumble_ParseBadgeFromCupContainer

```
asset RankedRumble_ParseBadgeFromCupContainer( ItemFlavor cupContainerItemFlavor )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sh_ranked_rumble.gnut`

<a id="RankedRumble_PartySizeNotQualified"></a>
### RankedRumble_PartySizeNotQualified

```
bool RankedRumble_PartySizeNotQualified( string playlistName, int partySize )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sh_ranked_rumble.gnut`

<a id="RankedRumble_SetBadgeTier"></a>
### RankedRumble_SetBadgeTier

```
void RankedRumble_SetBadgeTier( entity player, CupBakeryAssetData cupData, int ladderPosition, array< int > rewardTiers, float percentage )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sh_ranked_rumble.gnut`

<a id="RankedRumble_UpdateEHIRankedPlatformLadderPosition"></a>
### RankedRumble_UpdateEHIRankedPlatformLadderPosition

```
void RankedRumble_UpdateEHIRankedPlatformLadderPosition( EHI playerEHI, int rankedLadderPosition, int platformIndex )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sh_ranked_rumble.gnut`

<a id="RankedRumbleContainerInfo"></a>
### RankedRumbleContainerInfo

```
struct RankedRumbleContainerInfo
```
- kind script; VM SERVER; family cups; struct; source `scripts/vscripts/cups/sh_ranked_rumble.gnut`

```
int startTime = 0
int finishTime = 0
table< SettingsAssetGUID, RankedRumbleMainCupInfo > mainCups
table< SettingsAssetGUID, RankedRumbleCupInfo > allCups
ItemFlavor& rankedRumbleBadge
ItemFlavor& rankedPeriod
```

<a id="RankedRumbleCupInfo"></a>
### RankedRumbleCupInfo

```
struct RankedRumbleCupInfo
```
- kind script; VM SERVER; family cups; struct; source `scripts/vscripts/cups/sh_ranked_rumble.gnut`

```
ItemFlavor& cupItem
int platform
SettingsAssetGUID mainCupID
```

<a id="RankedRumbleMainCupInfo"></a>
### RankedRumbleMainCupInfo

```
struct RankedRumbleMainCupInfo
```
- kind script; VM SERVER; family cups; struct; source `scripts/vscripts/cups/sh_ranked_rumble.gnut`

```
ItemFlavor& mainCupItem
table< int, SettingsAssetGUID > platformCups
```

<a id="ShCups_LevelInit"></a>
### ShCups_LevelInit

```
void ShCups_LevelInit(  )
```
- kind script; VM SERVER, CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="ShCups_LevelInit_PostStats"></a>
### ShCups_LevelInit_PostStats

```
void ShCups_LevelInit_PostStats(  )
```
- kind script; VM SERVER, CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="ShCups_RegisterNetworking"></a>
### ShCups_RegisterNetworking

```
void ShCups_RegisterNetworking(  )
```
- kind script; VM SERVER, CLIENT; family cups; source `scripts/vscripts/cups/sh_cups.gnut`

<a id="ShRankedRumble_Init"></a>
### ShRankedRumble_Init

```
void ShRankedRumble_Init(  )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sh_ranked_rumble.gnut`

<a id="StatsRegister_RankedEventStats"></a>
### StatsRegister_RankedEventStats

```
void StatsRegister_RankedEventStats(  )
```
- kind script; VM CLIENT, UI; family cups; source `scripts/vscripts/cups/sh_ranked_event.gnut`

<a id="SvCups_Init"></a>
### SvCups_Init

```
void SvCups_Init(  )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sv_cups.gnut`

<a id="UICallback_MarkSeenRankedRumbleTutorial"></a>
### UICallback_MarkSeenRankedRumbleTutorial

```
void UICallback_MarkSeenRankedRumbleTutorial( entity player )
```
- kind script; VM SERVER; family cups; source `scripts/vscripts/cups/sh_ranked_rumble.gnut`

<a id="UICodeCallback_OnLeaderboardDataRetrieved"></a>
### UICodeCallback_OnLeaderboardDataRetrieved

```
void UICodeCallback_OnLeaderboardDataRetrieved( int cupID, int start, array<CupLeaderboardEntry> entries )
```
- kind script; VM UI; family cups; source `scripts/vscripts/cups/cl_cups.gnut`

<a id="UICodeCallback_OnServerMessageRecieved"></a>
### UICodeCallback_OnServerMessageRecieved

```
void UICodeCallback_OnServerMessageRecieved( int messageType, SettingsAssetGUID cupID, string squadID )
```
- kind script; VM UI; family cups; source `scripts/vscripts/cups/cl_cups.gnut`

<a id="UserCupEntryData"></a>
### UserCupEntryData

```
struct UserCupEntryData
```
- kind script; VM SERVER, CLIENT, UI; family cups; struct; source `scripts/vscripts/cups/sh_cups.gnut`

```
bool registered = false
int cupIndex
int cupID
string squadID
int score
int numMatches
```
