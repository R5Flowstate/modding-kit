# S30 script API reference

## Family: rtk (1505 entries)

<a id="AccountTrack_OpenInfoDialog"></a>
### AccountTrack_OpenInfoDialog

```
void AccountTrack_OpenInfoDialog( var button )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/seasonal_hub/rtk_seasonal_hub_controller.nut`

<a id="AccountTrack_PopulateAboutText"></a>
### AccountTrack_PopulateAboutText

```
array< featureTutorialTab > AccountTrack_PopulateAboutText(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/seasonal_hub/rtk_seasonal_hub_controller.nut`

<a id="ApexCupMenu_JumpToMatchHistory"></a>
### ApexCupMenu_JumpToMatchHistory

```
void ApexCupMenu_JumpToMatchHistory(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/rtk_apex_cup_menu.nut`

<a id="AssignMenuGUID"></a>
### AssignMenuGUID

```
int AssignMenuGUID(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/footer/rtk_footers.nut`

<a id="BattlePassV2_GetInstantRewardModelForTier"></a>
### BattlePassV2_GetInstantRewardModelForTier

```
RTKBattlepassMoreInfoInstantData BattlePassV2_GetInstantRewardModelForTier( ItemFlavor pass, int tier )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_more_info_controller.nut`

<a id="BattlePassV2_TierHasInstantRewards"></a>
### BattlePassV2_TierHasInstantRewards

```
bool BattlePassV2_TierHasInstantRewards( ItemFlavor pass, int tier )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_more_info_controller.nut`

<a id="BonusBreakdownInfo"></a>
### BonusBreakdownInfo

```
struct BonusBreakdownInfo
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/post_game/progression/rtk_postgame_progression_controller.nut`

```
string bonusName = ""
string bonusStat = ""
int bonusValue = 0
bool crossOut = false
bool isInfo = false
string tooltipTitle = ""
string tooltipBody = ""
```

<a id="BrowseLootPoolMenu_CancelOpeningScreen"></a>
### BrowseLootPoolMenu_CancelOpeningScreen

```
void BrowseLootPoolMenu_CancelOpeningScreen(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/browse_loot_pool/rtk_browse_loot_pool_controller.nut`

<a id="BrowseLootPoolMenu_OpenWithPacks"></a>
### BrowseLootPoolMenu_OpenWithPacks

```
void BrowseLootPoolMenu_OpenWithPacks( array<ItemFlavor> packs, string previousMenuName, array<GRXScriptOffer> originalOffer = [ ] )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/browse_loot_pool/rtk_browse_loot_pool_controller.nut`

<a id="ClientToUI_OpenMassPackRewardsMenu"></a>
### ClientToUI_OpenMassPackRewardsMenu

```
void ClientToUI_OpenMassPackRewardsMenu(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/mass_pack_opening/rtk_mass_pack_opening_controller.nut`

<a id="CLMassLootBoxCeremony_Init"></a>
### CLMassLootBoxCeremony_Init

```
void CLMassLootBoxCeremony_Init(  )
```
- kind script; VM CLIENT; family rtk; source `scripts/vscripts/rtk/menus/mass_pack_opening/rtk_mass_pack_opening_controller.nut`

<a id="CosmeticEquipScreenInitSettings"></a>
### CosmeticEquipScreenInitSettings

```
struct CosmeticEquipScreenInitSettings
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

```
array<LoadoutEntry> loadoutEntries
array<string> sortFuncNames
int functionref( ItemFlavor ) sortOrdinalFunc = null
bool functionref( ItemFlavor, array<LoadoutEntry> ) filterFunc = null
bool functionref( ItemFlavor ) isEmptyFunc = null
array<ItemFlavor> functionref() getItemFlavListFuncOverride = null
int functionref() getCurrentEquipGUIDOverride = null
bool ignoreDefaultItemForOwnedCount = false
bool shouldIgnoreOtherSlotsForOwnedCount = false
```

<a id="CurrencyDescriptionData"></a>
### CurrencyDescriptionData

```
struct CurrencyDescriptionData
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/dialogs/wallet/components/rtk_wallet_inventory_controller.nut`

```
asset image
int total
string description
string expirationInfo
```

<a id="CurrencyPurchaseData"></a>
### CurrencyPurchaseData

```
struct CurrencyPurchaseData
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/dialogs/wallet/components/rtk_wallet_coins_purchase_controller.nut`

```
asset image
string originalPriceDesc
string priceDesc
string totalValueDesc
string baseValueDesc
string bonusDesc
bool isCondensed
bool makeRoomForOriginalPrice
int currencyType
int spanCellsHorizontal
int spanCellsVertical
string firstPurchaseACBonus
bool showCondensedBonusText
vector totalValuePos
vector baseAndBonusPos
```

<a id="CurrencyPurchaseItems"></a>
### CurrencyPurchaseItems

```
struct CurrencyPurchaseItems
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/dialogs/wallet/components/rtk_wallet_coins_purchase_controller.nut`

```
string taxNoticeMessage
string firstTimeAcMessage
string firstTimeAcLegalDisclaimer
string giftDisclaimer
string nXEndOfServiceDisclaimer
string discountText
asset discountImage
array<CurrencyPurchaseData> itemsArray
```

<a id="DeathScreenSquadSummary_RTKInitialize"></a>
### DeathScreenSquadSummary_RTKInitialize

```
void DeathScreenSquadSummary_RTKInitialize( var panel )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/end_match_flow/rtk_death_screen_squad_summary.nut`

<a id="eBattlepassNavigationRoot"></a>
### eBattlepassNavigationRoot

```
enum eBattlepassNavigationRoot
```
- kind script; VM UI; family rtk; enum; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_controller.nut`

```
TRACK_SELECTION = 0
PRIZE_TRACK = 1
LEGEND_TRACK = 2
_COUNT
```

<a id="eBattlepassSelectorType"></a>
### eBattlepassSelectorType

```
enum eBattlepassSelectorType
```
- kind script; VM UI; family rtk; enum; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_controller.nut`

```
NONE = 0
DEFAULT = 1
BADGE = 2
_COUNT
```

<a id="eBattlepassViewMode"></a>
### eBattlepassViewMode

```
enum eBattlepassViewMode
```
- kind script; VM UI; family rtk; enum; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_controller.nut`

```
FREE = 0
PREMIUM = 1
ELITE = 2
BATTLEPASS_BADGE = 3
NEWPLAYER = 4
NEWPLAYER_BADGE = 5
EVENT = 6
RETURNING_PLAYER = 7
LEGEND = 8
ACCOUNT = 9
_COUNT
```

<a id="eChallengeListItemButtonType"></a>
### eChallengeListItemButtonType

```
enum eChallengeListItemButtonType
```
- kind script; VM UI; family rtk; enum; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_components.nut`

```
BASIC
META
EITHER
NARRATIVE
```

<a id="eCosmeticPreviewType"></a>
### eCosmeticPreviewType

```
enum eCosmeticPreviewType
```
- kind script; VM UI; family rtk; enum; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

```
IMAGE
BINK
WEAPON_MODEL
CHARACTER_MODEL
MELEE_MODEL
CHARACTER_GARMENT
_COUNT
```

<a id="eCrossProgressionState"></a>
### eCrossProgressionState

```
enum eCrossProgressionState
```
- kind script; VM UI; family rtk; enum; source `scripts/vscripts/rtk/menus/cross_progression/rtk_cross_progression.nut`

```
ANNOUNCEMENT
MIGRATING
MIGRATED
_COUNT
```

<a id="eEarnedState"></a>
### eEarnedState

```
enum eEarnedState
```
- kind script; VM UI; family rtk; enum; source `scripts/vscripts/rtk/menus/bonus_meter/rtk_bonus_meter_controller.nut`

```
CAN_EARN_EARNED
CANNOT_EARN
CAN_EARN_NOT_EARNED
```

<a id="eEventGiftingButtonState"></a>
### eEventGiftingButtonState

```
enum eEventGiftingButtonState
```
- kind script; VM UI; family rtk; enum; source `scripts/vscripts/rtk/menus/events/rtk_events_panel_controller.nut`

```
AVAILABLE
UNAVAILABLE
GIFTING_EXCEEDED
NOT_ENOUGH_LEVEL
TWO_FACTOR_DISABLED
```

<a id="eEventPackPurchaseButtonState"></a>
### eEventPackPurchaseButtonState

```
enum eEventPackPurchaseButtonState
```
- kind script; VM UI; family rtk; enum; source `scripts/vscripts/rtk/menus/events/rtk_events_panel_controller.nut`

```
AVAILABLE
COMPLETED
UNAVAILABLE
```

<a id="eEventsPanelPage"></a>
### eEventsPanelPage

```
enum eEventsPanelPage
```
- kind script; VM UI; family rtk; enum; source `scripts/vscripts/rtk/menus/events/rtk_events_panel_controller.nut`

```
LANDING = 0
COLLECTION_EVENT = 1
MILESTONES = 2
EVENT_SHOP = 4
PRIZE_TRACKER = 5
```

<a id="eGameModeSelectTileActions"></a>
### eGameModeSelectTileActions

```
enum eGameModeSelectTileActions
```
- kind script; VM UI; family rtk; enum; source `scripts/vscripts/rtk/menus/game_mode_select/rtk_game_mode_select_controller.nut`

```
DEFAULT
RANKED
ROAD_TO_RANKED
```

<a id="eInspectPreviewType"></a>
### eInspectPreviewType

```
enum eInspectPreviewType
```
- kind script; VM UI; family rtk; enum; source `scripts/vscripts/rtk/menus/inspect/rtk_inspect_screen_controller.nut`

```
MODEL
BINK
_COUNT
```

<a id="eInspectScreenItemState"></a>
### eInspectScreenItemState

```
enum eInspectScreenItemState
```
- kind script; VM UI; family rtk; enum; source `scripts/vscripts/rtk/menus/inspect/rtk_inspect_screen_controller.nut`

```
INVALID = -1
UNAVAILABLE = 0
UNAFFORDABLE_COINS = 1
UNAFFORDABLE_EXOTIC_SHARDS = 2
OWNED = 3
BASE_ITEM_REQUIRED = 4
SET_ITEM_REQUIRED = 5
EVENT_REWARD = 6
AVAILABLE = 7
```

<a id="eMeleeCustomizationItemState"></a>
### eMeleeCustomizationItemState

```
enum eMeleeCustomizationItemState
```
- kind script; VM UI; family rtk; enum; source `scripts/vscripts/rtk/menus/melee/rtk_melee_customization_screen_controller.nut`

```
LOCKED
AVAILABLE
SELECTED
EQUIPPED
SELECTED_AND_EQUIPPED
SELECTED_AND_LOCKED
_COUNT
```

<a id="eMeleeCustomizationTab"></a>
### eMeleeCustomizationTab

```
enum eMeleeCustomizationTab
```
- kind script; VM UI; family rtk; enum; source `scripts/vscripts/rtk/menus/melee/rtk_melee_customization_screen_controller.nut`

```
SETS
BLADE
THEME
POWER_SOURCE
DEATHBOX
_COUNT
```

<a id="EMPTY_BADGE_GUID"></a>
### EMPTY_BADGE_GUID

```
const int EMPTY_BADGE_GUID = 1488777442
```
- kind script; VM UI; family rtk; const; source `scripts/vscripts/rtk/menus/mass_pack_opening/rtk_mass_pack_rewards_controller.nut`

<a id="ePackOpeningSelectionButtonState"></a>
### ePackOpeningSelectionButtonState

```
enum ePackOpeningSelectionButtonState
```
- kind script; VM UI; family rtk; enum; source `scripts/vscripts/rtk/menus/pack_opening_selection/rtk_pack_opening_selection_controller.nut`

```
IDLE
SELECTED
HIGHLIGHTED
DISABLED
```

<a id="ePanelImageButtonState"></a>
### ePanelImageButtonState

```
enum ePanelImageButtonState
```
- kind script; VM UI; family rtk; enum; source `scripts/vscripts/rtk/dialogs/rtk_panel_image_button_modal_controller.nut`

```
AVAILABLE
SELECTED
UNAVAILABLE
LOCKED
```

<a id="ePassPurchaseTab"></a>
### ePassPurchaseTab

```
enum ePassPurchaseTab
```
- kind script; VM UI; family rtk; enum; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_purchase_controller.nut`

```
INVALID = -1
PREMIUM = 0
ULTIMATE = 1
ULTIMATE_PLUS = 2
```

<a id="ePurchaseDialogButtonState"></a>
### ePurchaseDialogButtonState

```
enum ePurchaseDialogButtonState
```
- kind script; VM UI; family rtk; enum; source `scripts/vscripts/rtk/dialogs/rtk_purchase_pack_selection_controller.nut`

```
AVAILABLE
GET_COINS
INSUFICIENT_FUNDS
UNAVAILABLE
PROCESSING
SUCCESS
```

<a id="eRTKGameModeSelectPlaylistSquadSizeState"></a>
### eRTKGameModeSelectPlaylistSquadSizeState

```
enum eRTKGameModeSelectPlaylistSquadSizeState
```
- kind script; VM UI; family rtk; enum; source `scripts/vscripts/rtk/menus/game_mode_select/rtk_game_mode_select_controller.nut`

```
ONLY_OPTION
SELECTED
UNSELECTED
```

<a id="eShopCurrencyProgression"></a>
### eShopCurrencyProgression

```
enum eShopCurrencyProgression
```
- kind script; VM UI; family rtk; enum; source `scripts/vscripts/rtk/menus/events/rtk_event_shop_controller.nut`

```
GAMEPLAY
CHALLENGES
```

<a id="eShopItemState"></a>
### eShopItemState

```
enum eShopItemState
```
- kind script; VM UI; family rtk; enum; source `scripts/vscripts/rtk/menus/events/rtk_event_shop_controller.nut`

```
UNAVAILABLE = -1
AVAILABLE = 0
OWNED = 1
LOCKED = 2
UNAFFORDABLE = 3
_COUNT
```

<a id="eStoreGridItemType"></a>
### eStoreGridItemType

```
enum eStoreGridItemType
```
- kind script; VM UI; family rtk; enum; source `scripts/vscripts/rtk/menus/store/rtk_store_item_shop.nut`

```
OFFER_1_1 = 0
OFFER_2_1 = 1
OFFER_1_2 = 2
OFFER_2_2 = 3
DIVIDER = 4
DIVIDER_ARROW = 5
INFO_PANEL = 6
INFO_MED = 7
BLANK = 8
INFO_LRG = 9
INFO_XLG = 10
OFFER_PERSONAL = 11
OFFER_3_2 = 12
HEIRLOOM = 13
PRESTIGE = 14
ARTIFACT_SET = 15
ARTIFACT = 16
EXOTIC = 17
INFO_SML = 18
UNIVERSAL_SET = 19
UNIVERSAL = 20
DIVIDER_LOCK = 21
WEAPON_SET = 22
WEAPON = 23
BONUS_METER = 24
CHAINED_OFFER_1_2 = 25
CHAINED_OFFER_2_2 = 26
DIVIDER_OWNED = 27
INFO_WIDE = 28
BULK_OFFERS_ID = 29
```

<a id="eSweepstakesFlow"></a>
### eSweepstakesFlow

```
enum eSweepstakesFlow
```
- kind script; VM UI; family rtk; enum; source `scripts/vscripts/rtk/menus/events/rtk_event_shop_sweepstakes_flow.nut`

```
TOKEN_SELECTOR
CONFIRM_ENTRY
DONE
_COUNT
```

<a id="eTabbedModalType"></a>
### eTabbedModalType

```
enum eTabbedModalType
```
- kind script; VM UI; family rtk; enum; source `scripts/vscripts/rtk/dialogs/rtk_tabbed_modal_controller.nut`

```
WALLET_INVENTORY
WALLET_APEX_COINS
WALLET_EXOTIC_SHARDS
```

<a id="eTreeUpgradeState"></a>
### eTreeUpgradeState

```
enum eTreeUpgradeState
```
- kind script; VM UI; family rtk; enum; source `scripts/vscripts/rtk/menus/legend_upgrades/components/rtk_legend_upgrades_tree_controller.nut`

```
LOCKED
SELECTABLE
SELECTED
NOT_SELECTED
_COUNT
```

<a id="eTutorialAnchor"></a>
### eTutorialAnchor

```
enum eTutorialAnchor
```
- kind script; VM UI; family rtk; enum; source `scripts/vscripts/rtk/menus/tutorial_overlay/rtk_tutorial_overlay_controller.nut`

```
LEFT
RIGHT
```

<a id="eTutorialOverlayID"></a>
### eTutorialOverlayID

```
enum eTutorialOverlayID
```
- kind script; VM UI; family rtk; enum; source `scripts/vscripts/rtk/menus/tutorial_overlay/rtk_tutorial_overlay_controller.nut`

```
READY_UP
APEX_PACK
SEASONAL_REPUTATION
SOCIAL
SETTINGS
GLOBAL_PROGRESSION
RANKED_UNLOCK
```

<a id="EventShop_GetActiveTierBindingPath"></a>
### EventShop_GetActiveTierBindingPath

```
string EventShop_GetActiveTierBindingPath(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/rtk_event_shop_controller.nut`

<a id="EventShop_GetSweepstakesOffer"></a>
### EventShop_GetSweepstakesOffer

```
GRXScriptOffer EventShop_GetSweepstakesOffer(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/rtk_event_shop_controller.nut`

<a id="EventShop_IsOfferInShop"></a>
### EventShop_IsOfferInShop

```
bool EventShop_IsOfferInShop( GRXScriptOffer offer )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/rtk_event_shop_controller.nut`

<a id="EventShop_UpdatePreviewedOffer"></a>
### EventShop_UpdatePreviewedOffer

```
void EventShop_UpdatePreviewedOffer(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/rtk_event_shop_controller.nut`

<a id="EventsPanel_CanStartCarouselThreads"></a>
### EventsPanel_CanStartCarouselThreads

```
bool EventsPanel_CanStartCarouselThreads(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/rtk_events_panel_controller.nut`

<a id="EventsPanel_CloseAndReturnToLobby"></a>
### EventsPanel_CloseAndReturnToLobby

```
void EventsPanel_CloseAndReturnToLobby(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/rtk_events_panel_controller.nut`

<a id="EventsPanel_GetCurrentPageIndex"></a>
### EventsPanel_GetCurrentPageIndex

```
int EventsPanel_GetCurrentPageIndex(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/rtk_events_panel_controller.nut`

<a id="EventsPanel_GetRTKRoot"></a>
### EventsPanel_GetRTKRoot

```
rtk_panel ornull EventsPanel_GetRTKRoot(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/rtk_events_panel_controller.nut`

<a id="EventsPanel_GoToPage"></a>
### EventsPanel_GoToPage

```
void EventsPanel_GoToPage( int page )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/rtk_events_panel_controller.nut`

<a id="EventsPanel_SaveDeepLink"></a>
### EventsPanel_SaveDeepLink

```
void EventsPanel_SaveDeepLink( string link )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/rtk_events_panel_controller.nut`

<a id="EventsPanel_SetOpenPageIndex"></a>
### EventsPanel_SetOpenPageIndex

```
void EventsPanel_SetOpenPageIndex( int page )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/rtk_events_panel_controller.nut`

<a id="eWishlistDialogState"></a>
### eWishlistDialogState

```
enum eWishlistDialogState
```
- kind script; VM UI; family rtk; enum; source `scripts/vscripts/rtk/menus/wishlist/rtk_wishlist_dialog_controller.nut`

```
ACTIVATE
RECOMMENDED
INVALID
MAYBE_INVALID
```

<a id="eWishlistWidgetState"></a>
### eWishlistWidgetState

```
enum eWishlistWidgetState
```
- kind script; VM UI; family rtk; enum; source `scripts/vscripts/rtk/menus/wishlist/rtk_wishlist_widget_controller.nut`

```
INACTIVE
ACTIVE
COMPLETED
```

<a id="FEATURE_ACCOUNT_PASS_TUTORIAL"></a>
### FEATURE_ACCOUNT_PASS_TUTORIAL

```
const string FEATURE_ACCOUNT_PASS_TUTORIAL = " "
```
- kind script; VM UI; family rtk; const; source `scripts/vscripts/rtk/menus/seasonal_hub/rtk_seasonal_hub_controller.nut`

<a id="FEATURE_EVENT_SHOP_TUTORIAL"></a>
### FEATURE_EVENT_SHOP_TUTORIAL

```
const string FEATURE_EVENT_SHOP_TUTORIAL = " "
```
- kind script; VM UI; family rtk; const; source `scripts/vscripts/rtk/menus/events/rtk_events_panel_controller.nut`

<a id="FEATURE_WEAPON_MASTERY_TUTORIAL"></a>
### FEATURE_WEAPON_MASTERY_TUTORIAL

```
const string FEATURE_WEAPON_MASTERY_TUTORIAL = " "
```
- kind script; VM UI; family rtk; const; source `scripts/vscripts/rtk/menus/mastery/weapons/rtk_weapon_mastery_screen_controller.nut`

<a id="GameModeSelect_ApplyTileDefaults"></a>
### GameModeSelect_ApplyTileDefaults

```
void GameModeSelect_ApplyTileDefaults( RTKGameModeSelectPlaylistButton_Struct playlistButton, array< string > scheduleNameToTileDefaults )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_mode_select/rtk_game_mode_select_controller.nut`

<a id="GameModeSelect_ScheduleNameToDefaultPillarColor"></a>
### GameModeSelect_ScheduleNameToDefaultPillarColor

```
vector GameModeSelect_ScheduleNameToDefaultPillarColor( string scheduleName )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_mode_select/rtk_game_mode_select_controller.nut`

<a id="GameModeSelect_ScheduleNameToDefaultPillarColorLightness"></a>
### GameModeSelect_ScheduleNameToDefaultPillarColorLightness

```
float GameModeSelect_ScheduleNameToDefaultPillarColorLightness( string scheduleName )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_mode_select/rtk_game_mode_select_controller.nut`

<a id="GameModeSelect_ScheduleNameToTileDefaults"></a>
### GameModeSelect_ScheduleNameToTileDefaults

```
array< string > GameModeSelect_ScheduleNameToTileDefaults( string scheduleName )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_mode_select/rtk_game_mode_select_controller.nut`

<a id="GameModeSelect_ScheduleNameToTileDefaultsMap"></a>
### GameModeSelect_ScheduleNameToTileDefaultsMap

```
table< string, array< string > > GameModeSelect_ScheduleNameToTileDefaultsMap(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_mode_select/rtk_game_mode_select_controller.nut`

<a id="GetActiveBuffetEvent"></a>
### GetActiveBuffetEvent

```
ItemFlavor ornull GetActiveBuffetEvent(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/prize_tracker/rtk_events_prize_tracker_controller.nut`

<a id="GetApexCupTierText"></a>
### GetApexCupTierText

```
string GetApexCupTierText( int input, int offset = 0 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/rtk_apex_cup_mutators.nut`

<a id="GetBattlepassRarityColor"></a>
### GetBattlepassRarityColor

```
vector GetBattlepassRarityColor( int quality, bool brightColor = true )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_controller.nut`

<a id="GetCurrentPassLevelCompletionFrac"></a>
### GetCurrentPassLevelCompletionFrac

```
float GetCurrentPassLevelCompletionFrac( ItemFlavor pass, int passType )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_controller.nut`

<a id="GetEventGiftButtonState"></a>
### GetEventGiftButtonState

```
int GetEventGiftButtonState( array<GRXScriptOffer> offers )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/rtk_events_panel_controller.nut`

<a id="GetEventPurchaseButtonState"></a>
### GetEventPurchaseButtonState

```
int GetEventPurchaseButtonState( array<GRXScriptOffer> offers )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/rtk_events_panel_controller.nut`

<a id="GetLootPoolItemInfoStruct"></a>
### GetLootPoolItemInfoStruct

```
RTKBrowseLootPoolItem GetLootPoolItemInfoStruct( ItemFlavor itemFlavor )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/mass_pack_opening/rtk_mass_pack_rewards_controller.nut`

<a id="GetMeleeCustomizationItemModel"></a>
### GetMeleeCustomizationItemModel

```
RTKMeleeCustomizationItemModel GetMeleeCustomizationItemModel( ItemFlavor meleeItemFlav, int itemType )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/melee/rtk_melee_customization_screen_controller.nut`

<a id="GetNextPassReward"></a>
### GetNextPassReward

```
BattlePassReward GetNextPassReward( ItemFlavor activePass, int passType )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_controller.nut`

<a id="GetNextPassRewardData"></a>
### GetNextPassRewardData

```
RTKBattlepassTrackItemStruct GetNextPassRewardData( int passType, ItemFlavor ornull activePass = null )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_controller.nut`

<a id="GetPass"></a>
### GetPass

```
ItemFlavor ornull GetPass( int passType = -1 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_controller.nut`

<a id="GetPassDisplayLevelFromActualLevel"></a>
### GetPassDisplayLevelFromActualLevel

```
int GetPassDisplayLevelFromActualLevel( ItemFlavor pass, int passType, int actualLevel )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_controller.nut`

<a id="GetPassItemSecondaryIcon"></a>
### GetPassItemSecondaryIcon

```
asset GetPassItemSecondaryIcon( ItemFlavor flav, ItemFlavor activePass )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_controller.nut`

<a id="GetPassLevel"></a>
### GetPassLevel

```
int GetPassLevel( entity player, ItemFlavor pass, int passType, bool getPreviousLevel = false )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_controller.nut`

<a id="GetPassLevelForXP"></a>
### GetPassLevelForXP

```
int GetPassLevelForXP( ItemFlavor pass, int xp, int passType )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_controller.nut`

<a id="GetPassModel"></a>
### GetPassModel

```
rtk_struct GetPassModel( int passType = -1 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_controller.nut`

<a id="GetPassModelName"></a>
### GetPassModelName

```
string GetPassModelName( int passType = -1 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_controller.nut`

<a id="GetPassXPProgress"></a>
### GetPassXPProgress

```
int GetPassXPProgress( EHI playerEHI, ItemFlavor activePass, int passType, bool getPreviousProgress = false )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_controller.nut`

<a id="GetSelectedLegendPass"></a>
### GetSelectedLegendPass

```
ItemFlavor ornull GetSelectedLegendPass(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/battlepass/rtk_legendpass_controller.nut`

<a id="GetTotalPassXPForLevel"></a>
### GetTotalPassXPForLevel

```
int GetTotalPassXPForLevel( ItemFlavor pass, int goalLevel, int passType )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_controller.nut`

<a id="InitAccountHub"></a>
### InitAccountHub

```
void InitAccountHub( var newMenuArg )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/seasonal_hub/rtk_seasonal_hub_controller.nut`

<a id="InitAccountTrackPanel"></a>
### InitAccountTrackPanel

```
void InitAccountTrackPanel( var panel )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/seasonal_hub/rtk_seasonal_hub_controller.nut`

<a id="InitApexPacksPanelFooterOptions"></a>
### InitApexPacksPanelFooterOptions

```
void InitApexPacksPanelFooterOptions( var panel )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/store/apex_packs/rtk_apex_packs_panel_controller.nut`

<a id="InitBrowseLootPoolMenu"></a>
### InitBrowseLootPoolMenu

```
void InitBrowseLootPoolMenu( var menu )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/browse_loot_pool/rtk_browse_loot_pool_controller.nut`

<a id="InitChallengesGenericInspectMenu"></a>
### InitChallengesGenericInspectMenu

```
void InitChallengesGenericInspectMenu( var menu )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_generic_inspect_controller.nut`

<a id="InitChallengesKeyArtInspectMenu"></a>
### InitChallengesKeyArtInspectMenu

```
void InitChallengesKeyArtInspectMenu( var menu )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_key_art_inspect_controller.nut`

<a id="InitChallengesPanel"></a>
### InitChallengesPanel

```
void InitChallengesPanel( var panel )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_screen_controller.nut`

<a id="InitCupInfoDialog"></a>
### InitCupInfoDialog

```
void InitCupInfoDialog( var newMenuArg )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/rtk_cup_info_dialog.nut`

<a id="InitMassLootBoxMenu"></a>
### InitMassLootBoxMenu

```
void InitMassLootBoxMenu( var menu )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/mass_pack_opening/rtk_mass_pack_opening_controller.nut`

<a id="InitMeleeCustomizationMenu"></a>
### InitMeleeCustomizationMenu

```
void InitMeleeCustomizationMenu( var menu )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/melee/rtk_melee_customization_screen_controller.nut`

<a id="InitMeleeCustomizationPanel"></a>
### InitMeleeCustomizationPanel

```
void InitMeleeCustomizationPanel( var panel )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/melee/rtk_melee_customization_screen_controller.nut`

<a id="InitMilestonePackInfoDialog"></a>
### InitMilestonePackInfoDialog

```
void InitMilestonePackInfoDialog( var newMenuArg )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/milestone/rtk_milestone_event_pack_info_controller.nut`

<a id="InitOrdnancePanel"></a>
### InitOrdnancePanel

```
void InitOrdnancePanel( var panel )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_armory_ordnances_controller.nut`

<a id="InitOrdnanceSkinsPanel"></a>
### InitOrdnanceSkinsPanel

```
void InitOrdnanceSkinsPanel( var panel )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_armory_ordnances_controller.nut`

<a id="InitPerLegendpassMenu"></a>
### InitPerLegendpassMenu

```
void InitPerLegendpassMenu( var newMenuArg )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/battlepass/rtk_legendpass_controller.nut`

<a id="InitPurchasePackSelectionDialog"></a>
### InitPurchasePackSelectionDialog

```
void InitPurchasePackSelectionDialog( var newMenuArg )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/dialogs/rtk_purchase_pack_selection_controller.nut`

<a id="InitPurchaseRetroPackSelectionDialog"></a>
### InitPurchaseRetroPackSelectionDialog

```
void InitPurchaseRetroPackSelectionDialog( var newMenuArg )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/dialogs/rtk_purchase_retro_pack_selection_controller.nut`

<a id="InitRadioPlayDialog"></a>
### InitRadioPlayDialog

```
void InitRadioPlayDialog( var menu )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/radio_play/rtk_radio_play_controller.nut`

<a id="InitRankedInfoPanel"></a>
### InitRankedInfoPanel

```
void InitRankedInfoPanel( var panel )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/rumble_ranked_v2/ranked_info_controller.nut`

<a id="InitRTKApexCupHistory"></a>
### InitRTKApexCupHistory

```
void InitRTKApexCupHistory( var panel )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/tabs/rtk_apex_cup_history.nut`

<a id="InitRTKApexCupLeaderboard"></a>
### InitRTKApexCupLeaderboard

```
void InitRTKApexCupLeaderboard( var panel )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/tabs/rtk_apex_cup_leaderboard.nut`

<a id="InitRTKApexCupMenu"></a>
### InitRTKApexCupMenu

```
void InitRTKApexCupMenu( var menu )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/rtk_apex_cup_menu.nut`

<a id="InitRTKApexCupsOverview"></a>
### InitRTKApexCupsOverview

```
void InitRTKApexCupsOverview( var panel )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/rtk_apex_cup_overview.nut`

<a id="InitRTKArmoryCategoriesPanel"></a>
### InitRTKArmoryCategoriesPanel

```
void InitRTKArmoryCategoriesPanel( var panel )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/categories/rtk_armory_categories_controller.nut`

<a id="InitRTKArmoryMorePanel"></a>
### InitRTKArmoryMorePanel

```
void InitRTKArmoryMorePanel( var panel )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/more/rtk_armory_more_controller.nut`

<a id="InitRTKBattlePassMoreInfoMenu"></a>
### InitRTKBattlePassMoreInfoMenu

```
void InitRTKBattlePassMoreInfoMenu( var newMenuArg )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_more_info_controller.nut`

<a id="InitRTKBattlePassPurchaseMenu"></a>
### InitRTKBattlePassPurchaseMenu

```
void InitRTKBattlePassPurchaseMenu( var newMenuArg )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_purchase_controller.nut`

<a id="InitRTKBonusMeterPanel"></a>
### InitRTKBonusMeterPanel

```
void InitRTKBonusMeterPanel( var newMenuArg )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/bonus_meter/rtk_bonus_meter_controller.nut`

<a id="InitRTKCupInfoPoints"></a>
### InitRTKCupInfoPoints

```
void InitRTKCupInfoPoints( var panel )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/tabs/rtk_cup_info_points.nut`

<a id="InitRTKCupInfoTiers"></a>
### InitRTKCupInfoTiers

```
void InitRTKCupInfoTiers( var panel )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/tabs/rtk_cup_info_tiers.nut`

<a id="InitRTKEventsPanel"></a>
### InitRTKEventsPanel

```
void InitRTKEventsPanel( var panel )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/rtk_events_panel_controller.nut`

<a id="InitRTKGameModeSelectApexCups"></a>
### InitRTKGameModeSelectApexCups

```
void InitRTKGameModeSelectApexCups( var panel )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/rtk_gamemode_apex_cups.nut`

<a id="InitRTKGameModeSelectPanel"></a>
### InitRTKGameModeSelectPanel

```
void InitRTKGameModeSelectPanel( var panel )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_mode_select/rtk_game_mode_select_controller.nut`

<a id="InitRTKKnockFXPanel"></a>
### InitRTKKnockFXPanel

```
void InitRTKKnockFXPanel( var panel )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_armory_knock_fx_controller.nut`

<a id="InitRTKLegendLorePanel"></a>
### InitRTKLegendLorePanel

```
void InitRTKLegendLorePanel( var panel )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/lore/rtk_legend_lore_screen_controller.nut`

<a id="InitRTKLegendUpgradePanel"></a>
### InitRTKLegendUpgradePanel

```
void InitRTKLegendUpgradePanel( var panel )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/legend_upgrades/rtk_legend_upgrades_info_controller.nut`

<a id="InitRTKMassPackRewardsMenu"></a>
### InitRTKMassPackRewardsMenu

```
void InitRTKMassPackRewardsMenu( var menu )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/mass_pack_opening/rtk_mass_pack_rewards_controller.nut`

<a id="InitRTKOrdnancesMenu"></a>
### InitRTKOrdnancesMenu

```
void InitRTKOrdnancesMenu( var menu )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_armory_ordnances_controller.nut`

<a id="InitRTKPackOpeningSelectionMenu"></a>
### InitRTKPackOpeningSelectionMenu

```
void InitRTKPackOpeningSelectionMenu( var menu )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/pack_opening_selection/rtk_pack_opening_selection_controller.nut`

<a id="InitRTKPostgamePassesPanel"></a>
### InitRTKPostgamePassesPanel

```
void InitRTKPostgamePassesPanel( var panel )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/post_game/passes/rtk_postgame_passes_controller.nut`

<a id="InitRTKPostgamePassesPanelLobby"></a>
### InitRTKPostgamePassesPanelLobby

```
void InitRTKPostgamePassesPanelLobby( var panel )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/post_game/passes/rtk_postgame_passes_controller.nut`

<a id="InitRTKPostgameProgressionPanel"></a>
### InitRTKPostgameProgressionPanel

```
void InitRTKPostgameProgressionPanel( var panel )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/post_game/progression/rtk_postgame_progression_controller.nut`

<a id="InitRTKPostgameProgressionPanelLobby"></a>
### InitRTKPostgameProgressionPanelLobby

```
void InitRTKPostgameProgressionPanelLobby( var panel )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/post_game/progression/rtk_postgame_progression_controller.nut`

<a id="InitRTKPostGameWeaponsPanel"></a>
### InitRTKPostGameWeaponsPanel

```
void InitRTKPostGameWeaponsPanel( var panel )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/post_game/weapons/rtk_postgame_weapons_controller.nut`

<a id="InitRTKProgressionModifiersBoostPanel"></a>
### InitRTKProgressionModifiersBoostPanel

```
void InitRTKProgressionModifiersBoostPanel( var panel )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/progression_modifiers/info/rtk_progression_modifiers_controller.nut`

<a id="InitRTKProgressionModifiersInfoPanel"></a>
### InitRTKProgressionModifiersInfoPanel

```
void InitRTKProgressionModifiersInfoPanel( var panel )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/progression_modifiers/info/rtk_progression_modifiers_controller.nut`

<a id="InitRTKProgressionModifiersMenu"></a>
### InitRTKProgressionModifiersMenu

```
void InitRTKProgressionModifiersMenu( var menu )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/progression_modifiers/info/rtk_progression_modifiers_controller.nut`

<a id="InitRTKRankedRumbleLeaderboard"></a>
### InitRTKRankedRumbleLeaderboard

```
void InitRTKRankedRumbleLeaderboard( var panel )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/rumble_ranked_v2/rtk_ranked_rumble_leaderboard_controller.nut`

<a id="InitRTKRankedRumbleOverview"></a>
### InitRTKRankedRumbleOverview

```
void InitRTKRankedRumbleOverview( var panel )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/rumble_ranked_v2/rtk_ranked_rumble_overview_controller.nut`

<a id="InitRTKRankedRumbleTopMatches"></a>
### InitRTKRankedRumbleTopMatches

```
void InitRTKRankedRumbleTopMatches( var panel )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/rumble_ranked_v2/rtk_ranked_rumble_top_matches_controller.nut`

<a id="InitRTKRankedSplitResetDialog"></a>
### InitRTKRankedSplitResetDialog

```
void InitRTKRankedSplitResetDialog( var menu )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/ranked_reset/rtk_ranked_split_reset_controller.nut`

<a id="InitRTKSquadPanel"></a>
### InitRTKSquadPanel

```
void InitRTKSquadPanel( var panel )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/squad/rtk_squad_controller.nut`

<a id="InitRTKWeaponLorePanel"></a>
### InitRTKWeaponLorePanel

```
void InitRTKWeaponLorePanel( var panel )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/lore/rtk_weapon_lore_screen_controller.nut`

<a id="InitRTKWeaponMasteryPanel"></a>
### InitRTKWeaponMasteryPanel

```
void InitRTKWeaponMasteryPanel( var panel )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/mastery/weapons/rtk_weapon_mastery_screen_controller.nut`

<a id="InitRTKWeaponPlaygroundPanel"></a>
### InitRTKWeaponPlaygroundPanel

```
void InitRTKWeaponPlaygroundPanel( var panel )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/weapon_playground/rtk_weapon_playground_controller.nut`

<a id="InitRTKWishlistDialog"></a>
### InitRTKWishlistDialog

```
void InitRTKWishlistDialog( var menu )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/wishlist/rtk_wishlist_dialog_controller.nut`

<a id="InitRTKWishlistMenu"></a>
### InitRTKWishlistMenu

```
void InitRTKWishlistMenu( var menu )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/wishlist/rtk_wishlist_menu_controller.nut`

<a id="InitStatsHub"></a>
### InitStatsHub

```
void InitStatsHub( var newMenuArg )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/player_stats/rtk_stats_hub_controller.nut`

<a id="InitStatsPanel"></a>
### InitStatsPanel

```
void InitStatsPanel( var panel )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/player_stats/rtk_stats_screen_controller.nut`

<a id="InitStoreItemShop"></a>
### InitStoreItemShop

```
void InitStoreItemShop( var panel )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/store/rtk_store_item_shop.nut`

<a id="InitTutorialOverlay"></a>
### InitTutorialOverlay

```
void InitTutorialOverlay( var panel )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/tutorial_overlay/rtk_tutorial_overlay_controller.nut`

<a id="InitWeaponMasteryTrialsMenu"></a>
### InitWeaponMasteryTrialsMenu

```
void InitWeaponMasteryTrialsMenu( var menu )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/mastery/weapons/rtk_weapon_mastery_trials_screen_controller.nut`

<a id="IsEventPanelCurrentlyTopLevel"></a>
### IsEventPanelCurrentlyTopLevel

```
bool IsEventPanelCurrentlyTopLevel(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/rtk_events_panel_controller.nut`

<a id="IsLobbySquadStatusButtonFocused"></a>
### IsLobbySquadStatusButtonFocused

```
bool IsLobbySquadStatusButtonFocused(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/lobby/rtk_lobby_squad_status_button.nut`

<a id="IsPassComplete"></a>
### IsPassComplete

```
bool IsPassComplete( ItemFlavor pass, int passType )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_controller.nut`

<a id="JumpToChallenges"></a>
### JumpToChallenges

```
void JumpToChallenges( string link = "" )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_screen_controller.nut`

<a id="JumpToEventTab"></a>
### JumpToEventTab

```
void JumpToEventTab( string activateSubPanel = "" )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/rtk_events_panel_controller.nut`

<a id="MasteryXpChangesActionsModel"></a>
### MasteryXpChangesActionsModel

```
struct MasteryXpChangesActionsModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/post_game/weapons/rtk_postgame_weapons_controller.nut`

```
int index = 0
int xp = 0
string action = ""
string actionDescription = ""
```

<a id="MeleeCustomizationScreen_ClientToUI_UpdateDeathboxEquipState"></a>
### MeleeCustomizationScreen_ClientToUI_UpdateDeathboxEquipState

```
void MeleeCustomizationScreen_ClientToUI_UpdateDeathboxEquipState( int characterGUID, int meleeSkinGUID, int deathboxGUID )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/melee/rtk_melee_customization_screen_controller.nut`

<a id="NAV_TYPE_CLICK"></a>
### NAV_TYPE_CLICK

```
const string NAV_TYPE_CLICK = " "
```
- kind script; VM UI; family rtk; const; source `scripts/vscripts/rtk/menus/events/rtk_events_panel_controller.nut`

<a id="NAV_TYPE_DEEPLINK"></a>
### NAV_TYPE_DEEPLINK

```
const string NAV_TYPE_DEEPLINK = " "
```
- kind script; VM UI; family rtk; const; source `scripts/vscripts/rtk/menus/events/rtk_events_panel_controller.nut`

<a id="NEW_PLAYER_PASS_TUTORIAL"></a>
### NEW_PLAYER_PASS_TUTORIAL

```
const string NEW_PLAYER_PASS_TUTORIAL = " "
```
- kind script; VM UI; family rtk; const; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_screen_controller.nut`

<a id="NewPlayerPassInfoInitMenu"></a>
### NewPlayerPassInfoInitMenu

```
void NewPlayerPassInfoInitMenu( var menu )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/battlepass/new_player_pass/rtk_new_player_pass_info_panel.nut`

<a id="NOT_FIRST_TIME_NEW_PLAYER_PASS"></a>
### NOT_FIRST_TIME_NEW_PLAYER_PASS

```
const string NOT_FIRST_TIME_NEW_PLAYER_PASS = " "
```
- kind script; VM UI; family rtk; const; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_screen_controller.nut`

<a id="OnBattlepassCarouselPakLoaded"></a>
### OnBattlepassCarouselPakLoaded

```
void OnBattlepassCarouselPakLoaded( string pakName = "" )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_carousel_controller.nut`

<a id="OnGRXEventUpdate"></a>
### OnGRXEventUpdate

```
void OnGRXEventUpdate(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/rtk_events_panel_controller.nut`

<a id="OnGRXMassPackOpeningResultsAvailable"></a>
### OnGRXMassPackOpeningResultsAvailable

```
void OnGRXMassPackOpeningResultsAvailable(  )
```
- kind script; VM CLIENT; family rtk; source `scripts/vscripts/rtk/menus/mass_pack_opening/rtk_mass_pack_opening_controller.nut`

<a id="OPEN_PACKS_TUTORIAL"></a>
### OPEN_PACKS_TUTORIAL

```
const string OPEN_PACKS_TUTORIAL = " "
```
- kind script; VM UI; family rtk; const; source `scripts/vscripts/rtk/menus/pack_opening_selection/rtk_pack_opening_selection_controller.nut`

<a id="OPEN_PACKS_TUTORIAL_INFO"></a>
### OPEN_PACKS_TUTORIAL_INFO

```
const string OPEN_PACKS_TUTORIAL_INFO = " "
```
- kind script; VM UI; family rtk; const; source `scripts/vscripts/rtk/menus/pack_opening_selection/rtk_pack_opening_selection_controller.nut`

<a id="OpenArtifactCustomizationMenu"></a>
### OpenArtifactCustomizationMenu

```
void OpenArtifactCustomizationMenu( ItemFlavor itemFlav )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/melee/rtk_melee_customization_screen_controller.nut`

<a id="OpenBattlepassMoreInfo"></a>
### OpenBattlepassMoreInfo

```
void OpenBattlepassMoreInfo( var button )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_more_info_controller.nut`

<a id="OpenBattlepassPurchaseMenu"></a>
### OpenBattlepassPurchaseMenu

```
void OpenBattlepassPurchaseMenu( int tab = ePassPurchaseTab.ULTIMATE_PLUS, bool forceSet = false )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_purchase_controller.nut`

<a id="OpenChallengesGenericInspectPanel"></a>
### OpenChallengesGenericInspectPanel

```
void OpenChallengesGenericInspectPanel( ChallengeTile tileData )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_generic_inspect_controller.nut`

<a id="OpenChallengesInfo"></a>
### OpenChallengesInfo

```
void OpenChallengesInfo(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/battlepass/new_player_pass/rtk_new_player_pass_info_panel.nut`

<a id="OpenChallengesKeyArtInspectPanel"></a>
### OpenChallengesKeyArtInspectPanel

```
void OpenChallengesKeyArtInspectPanel( ChallengeTile tileData )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_key_art_inspect_controller.nut`

<a id="OpenChallengesMenu"></a>
### OpenChallengesMenu

```
void OpenChallengesMenu(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_screen_controller.nut`

<a id="OpenCharacterLegendPass"></a>
### OpenCharacterLegendPass

```
void OpenCharacterLegendPass( SettingsAssetGUID characterGUID )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/battlepass/rtk_legendpass_controller.nut`

<a id="OpenLegendPassPanel"></a>
### OpenLegendPassPanel

```
void OpenLegendPassPanel(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/battlepass/rtk_legendpass_controller.nut`

<a id="OpenMassPackOpeningMenu"></a>
### OpenMassPackOpeningMenu

```
void OpenMassPackOpeningMenu( ItemFlavor packFlavor, int quantity )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/mass_pack_opening/rtk_mass_pack_opening_controller.nut`

<a id="OpenMassPackRewardsMenu"></a>
### OpenMassPackRewardsMenu

```
void OpenMassPackRewardsMenu(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/mass_pack_opening/rtk_mass_pack_rewards_controller.nut`

<a id="OpenMilestonePackInfoDialog"></a>
### OpenMilestonePackInfoDialog

```
void OpenMilestonePackInfoDialog( ItemFlavor ornull activeEvent = null )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/milestone/rtk_milestone_event_pack_info_controller.nut`

<a id="OpenNewPlayerPassInfo"></a>
### OpenNewPlayerPassInfo

```
void OpenNewPlayerPassInfo( int passType = ePassType.INVALID )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/battlepass/new_player_pass/rtk_new_player_pass_info_panel.nut`

<a id="OpenPackOpeningSelectionMenu"></a>
### OpenPackOpeningSelectionMenu

```
void OpenPackOpeningSelectionMenu(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/pack_opening_selection/rtk_pack_opening_selection_controller.nut`

<a id="OpenProgressionModifiersMenu"></a>
### OpenProgressionModifiersMenu

```
void OpenProgressionModifiersMenu(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/progression_modifiers/info/rtk_progression_modifiers_controller.nut`

<a id="OpenPurchasePackSelectionDialog"></a>
### OpenPurchasePackSelectionDialog

```
void OpenPurchasePackSelectionDialog( bool isGift, ItemFlavor ornull activeEvent = null )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/dialogs/rtk_purchase_pack_selection_controller.nut`

<a id="OpenPurchaseRetroPackSelectionDialog"></a>
### OpenPurchaseRetroPackSelectionDialog

```
void OpenPurchaseRetroPackSelectionDialog( bool isGift, GRXScriptOffer offer )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/dialogs/rtk_purchase_retro_pack_selection_controller.nut`

<a id="OpenPurchaseRetroPackSelectionDialogWithPack"></a>
### OpenPurchaseRetroPackSelectionDialogWithPack

```
void OpenPurchaseRetroPackSelectionDialogWithPack( bool isGift, ItemFlavor pack )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/dialogs/rtk_purchase_retro_pack_selection_controller.nut`

<a id="OpenRankedSplitResetDialog"></a>
### OpenRankedSplitResetDialog

```
void OpenRankedSplitResetDialog(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/ranked_reset/rtk_ranked_split_reset_controller.nut`

<a id="OpenRewardSummaryMenu"></a>
### OpenRewardSummaryMenu

```
bool OpenRewardSummaryMenu( array<RewardItemFlavor> rewards, void functionref() onCloseRewardMenuCallback = null )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/mass_pack_opening/rtk_mass_pack_rewards_controller.nut`

<a id="OpenStatsHub"></a>
### OpenStatsHub

```
void OpenStatsHub( var button = null, string activateSubPanel = "" )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/player_stats/rtk_stats_hub_controller.nut`

<a id="OpenWishlistActivateDialog"></a>
### OpenWishlistActivateDialog

```
void OpenWishlistActivateDialog( Wishlist wishlist )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/wishlist/rtk_wishlist_dialog_controller.nut`

<a id="OpenWishlistMenu"></a>
### OpenWishlistMenu

```
void OpenWishlistMenu(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/wishlist/rtk_wishlist_menu_controller.nut`

<a id="OpenWishlistMenuSeeded"></a>
### OpenWishlistMenuSeeded

```
void OpenWishlistMenuSeeded(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/wishlist/rtk_wishlist_menu_controller.nut`

<a id="PassCanEquipReward"></a>
### PassCanEquipReward

```
bool PassCanEquipReward( ItemFlavor item )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_controller.nut`

<a id="PassEquipReward"></a>
### PassEquipReward

```
void PassEquipReward( SettingsAssetGUID itemGUID )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_controller.nut`

<a id="PostGame_GetFormatedTooltipDescriptionFromActiveBoosts"></a>
### PostGame_GetFormatedTooltipDescriptionFromActiveBoosts

```
string PostGame_GetFormatedTooltipDescriptionFromActiveBoosts( BoostTable boosts, int boostType )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/post_game/passes/rtk_postgame_passes_controller.nut`

<a id="PostGame_GetIconFromActiveBoosts"></a>
### PostGame_GetIconFromActiveBoosts

```
asset PostGame_GetIconFromActiveBoosts( BoostTable boosts, int boostType )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/post_game/passes/rtk_postgame_passes_controller.nut`

<a id="PostGameMasteryXpChangesModel"></a>
### PostGameMasteryXpChangesModel

```
struct PostGameMasteryXpChangesModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/post_game/weapons/rtk_postgame_weapons_controller.nut`

```
int index = 0
string name = ""
string id = ""
int guid
int lastXP = 0
int lastLevel = 0
int currentXP = 0
int currentLevel = 0
int currentLevelReqXP = 0
float currentProgPerc = 0.0
int xpChange = 0
float boostedProgPerc
bool leveledUp = false
bool boosted = false
array< MasteryXpChangesActionsModel > actions = []
```

<a id="PostGameWeaponMasteryModel"></a>
### PostGameWeaponMasteryModel

```
struct PostGameWeaponMasteryModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/post_game/weapons/rtk_postgame_weapons_controller.nut`

```
bool hasXpChanges = false
bool hasTrialChanges = false
int totalXP = 0
int numWeaponsUsed = 0
int numCelebrations = 0
```

<a id="PostGameWeaponMasteryTrialsChangedModel"></a>
### PostGameWeaponMasteryTrialsChangedModel

```
struct PostGameWeaponMasteryTrialsChangedModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/post_game/weapons/rtk_postgame_weapons_controller.nut`

```
string id = ""
int totalUpdated = 0
int totalRewards = 0
array< MasteryWeapon_ChangedTrial > changedTrials
array< MasteryWeapon_TrialQueryResult > allTrials
string name = ""
asset icon = $""
string tooltipTitle = ""
int totalTrials = 0
int trialsCompleted = 0
int trialsUnlocked = 0
```

<a id="PromoTrialsData"></a>
### PromoTrialsData

```
struct PromoTrialsData
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/post_game/progression/rtk_postgame_progression_controller.nut`

```
bool hasTrial = false
int trialsAttempts = 0
int maxTrialsAttempts = 1
int trialsCount = 0
array< RankedPromoTrial > trials = []
string trialsInfoString = ""
vector trialsStatusColor = <1, 1, 1>
vector trialsStatusBannerColor = <1, 1, 1>
float trialsStatusBannerAlpha = 0.0
string trialsStatusMessage = ""
```

<a id="RadioPlay_SetGUID"></a>
### RadioPlay_SetGUID

```
void RadioPlay_SetGUID( string GUID )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/radio_play/rtk_radio_play_controller.nut`

<a id="RadioPlay_SetOnCompleteCallback"></a>
### RadioPlay_SetOnCompleteCallback

```
void RadioPlay_SetOnCompleteCallback( void functionref() func )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/radio_play/rtk_radio_play_controller.nut`

<a id="RankedEventInfo"></a>
### RankedEventInfo

```
struct RankedEventInfo
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/post_game/progression/rtk_postgame_progression_controller.nut`

```
int endTime
array<RankedEventPlacementInfo> top10Placements
int top10Total
bool isStillOnPlacement
bool isCrossplayEnabled = true
int numMatchesPlayed
int topMatchesCount
bool shouldHide = false
bool isMicroEvent = false
string statString
RankedEventPlacementInfo& lastPlacement
RankedEventPlacementInfo& scoreToBeatPlacement
```

<a id="RankedEventPlacementInfo"></a>
### RankedEventPlacementInfo

```
struct RankedEventPlacementInfo
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/post_game/progression/rtk_postgame_progression_controller.nut`

```
int placement
string placementFormat = " "
int score
bool isReplaced
int replacedPlacement
bool hasNoScore
bool showArrow
```

<a id="RankedMatchSummaryExtraInfo"></a>
### RankedMatchSummaryExtraInfo

```
struct RankedMatchSummaryExtraInfo
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/post_game/progression/rtk_postgame_progression_controller.nut`

```
int entryCost = 0
int totalBonus = 0
int baseKillValue = 0
int numPlacementMatches = 0
int numCompletePlacementMatches = 0
bool isPlacement = false
array< BonusBreakdownInfo > breakdownBonuses = []
array< BonusBreakdownInfo > stats = []
array< BonusBreakdownInfo > placementBonuses = []
array< BonusBreakdownInfo > headers = []
RankedProgressBarData& progressData
string lastPlayedTime = " "
string lastGameMode = ""
PromoTrialsData& trialsData
bool showProtection = false
int protectionCurrent = 0
int protectionMax = 0
RTKApexCupHistoryModel& cupHistory
RankedEventInfo& rankedEventInfo
array< string > disclaimerTexts = []
string rankedRewardsDisclaimer = ""
string crossplayDisclaimer = ""
```

<a id="RankedMatchSummaryScreenData"></a>
### RankedMatchSummaryScreenData

```
struct RankedMatchSummaryScreenData
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/post_game/progression/rtk_postgame_progression_controller.nut`

```
bool isProgressPanelVisible = true
bool isRankUpAnimationInProgress = false
vector themeColor = <1, 1, 1>
vector titleTextColor = <1, 1, 1>
```

<a id="RankedProgressBarData"></a>
### RankedProgressBarData

```
struct RankedProgressBarData
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/post_game/progression/rtk_postgame_progression_controller.nut`

```
int startScore
int endScore
int totalRanks
int currentTweenIndex = 0
RankedProgressBarTweenData& currentTween
array< RankedProgressBarTweenData > tweens = []
```

<a id="RankedProgressBarTweenData"></a>
### RankedProgressBarTweenData

```
struct RankedProgressBarTweenData
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/post_game/progression/rtk_postgame_progression_controller.nut`

```
int minRankScore
int maxRankScore
int startScore
int endScore
float progressFracStart
float progressFracEnd
bool isDoubleBadge = false
bool hasPromoTrialAtEnd = false
asset promoTrialCapImage
RTKRankedBadgeModel& badge1
RTKRankedBadgeModel& badge2
int adjustedMinRankScore
int adjustedMaxRankScore
int adjustedStartScore
int adjustedEndScore
```

<a id="RankedPromoTrial"></a>
### RankedPromoTrial

```
struct RankedPromoTrial
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/post_game/progression/rtk_postgame_progression_controller.nut`

```
bool active
string description
int statGoal
int statCurrent
vector progressBarColor
```

<a id="RETURNING_PLAYER_PASS_TUTORIAL"></a>
### RETURNING_PLAYER_PASS_TUTORIAL

```
const string RETURNING_PLAYER_PASS_TUTORIAL = " "
```
- kind script; VM UI; family rtk; const; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_screen_controller.nut`

<a id="REWARDS_INFO_COUNT"></a>
### REWARDS_INFO_COUNT

```
const int REWARDS_INFO_COUNT = 3
```
- kind script; VM UI; family rtk; const; source `scripts/vscripts/rtk/menus/rumble_ranked_v2/rtk_ranked_rumble_overview_controller.nut`

<a id="ROAD_TO_RANKED_TUTORIAL"></a>
### ROAD_TO_RANKED_TUTORIAL

```
const string ROAD_TO_RANKED_TUTORIAL = " "
```
- kind script; VM UI; family rtk; const; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_screen_controller.nut`

<a id="RTK_DevAssert"></a>
### RTK_DevAssert

```
bool RTK_DevAssert( bool assertion, string contextString = "" )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_utility.nut`

<a id="RTK_MODELTYPE_COMMON"></a>
### RTK_MODELTYPE_COMMON

```
const string RTK_MODELTYPE_COMMON = " "
```
- kind script; VM CLIENT, UI; family rtk; const; source `scripts/vscripts/rtk/_rtk_data_model.nut`

<a id="RTK_MODELTYPE_GAMEPLAY"></a>
### RTK_MODELTYPE_GAMEPLAY

```
const string RTK_MODELTYPE_GAMEPLAY = " "
```
- kind script; VM CLIENT, UI; family rtk; const; source `scripts/vscripts/rtk/_rtk_data_model.nut`

<a id="RTK_MODELTYPE_MENUS"></a>
### RTK_MODELTYPE_MENUS

```
const string RTK_MODELTYPE_MENUS = " "
```
- kind script; VM CLIENT, UI; family rtk; const; source `scripts/vscripts/rtk/_rtk_data_model.nut`

<a id="RTK_ON_DESTROY_SIGNAL"></a>
### RTK_ON_DESTROY_SIGNAL

```
const string RTK_ON_DESTROY_SIGNAL = " "
```
- kind script; VM UI; family rtk; const; source `scripts/vscripts/rtk/_rtk_core.nut`

<a id="RTK_ON_DISABLE_SIGNAL"></a>
### RTK_ON_DISABLE_SIGNAL

```
const string RTK_ON_DISABLE_SIGNAL = " "
```
- kind script; VM UI; family rtk; const; source `scripts/vscripts/rtk/_rtk_core.nut`

<a id="RTKAccountProgressBarsModel"></a>
### RTKAccountProgressBarsModel

```
struct RTKAccountProgressBarsModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/post_game/progression/rtk_postgame_progression_controller.nut`

```
float progressFracStart
float boostFracStart
float progressFracEnd
float boostFracEnd
float animDuration
int startXP
int endXP
int maxLevelXP
int totalEarnedXP
RTKBadgeModel& currentBadge
RTKBadgeModel& nextBadge
```

<a id="RTKAccountProgressModel"></a>
### RTKAccountProgressModel

```
struct RTKAccountProgressModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/player_stats/rtk_stats_screen_controller.nut`

```
float progressFrac
string earnedXP
RTKBadgeModel& currentBadge
RTKBadgeModel& nextBadge
```

<a id="RTKAngledProgressBar_OnDrawBegin"></a>
### RTKAngledProgressBar_OnDrawBegin

```
void RTKAngledProgressBar_OnDrawBegin( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rui_behaviors/rtk_angled_progressbar.nut`

<a id="RTKAngledProgressBar_OnInitialize"></a>
### RTKAngledProgressBar_OnInitialize

```
void RTKAngledProgressBar_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rui_behaviors/rtk_angled_progressbar.nut`

<a id="RTKAngledProgressBar_Properties"></a>
### RTKAngledProgressBar_Properties

```
struct RTKAngledProgressBar_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/rui_behaviors/rtk_angled_progressbar.nut`

```
asset rui = $""
float current = 0
float max = 0
vector progressBarColor
vector progressBgColor
float progressBarAlpha
float progressBgAlpha
float angle
bool isDoubleSided = false
bool isForwardLeaning = false
bool isDraining = false
```

<a id="RTKAngledProgressBarExtensions_Animate"></a>
### RTKAngledProgressBarExtensions_Animate

```
void RTKAngledProgressBarExtensions_Animate( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rui_behaviors/rtk_angled_progressbar_extensions.nut`

<a id="RTKAngledProgressBarExtensions_HideOldProgress"></a>
### RTKAngledProgressBarExtensions_HideOldProgress

```
void RTKAngledProgressBarExtensions_HideOldProgress( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rui_behaviors/rtk_angled_progressbar_extensions.nut`

<a id="RTKAngledProgressBarExtensions_InitMetaData"></a>
### RTKAngledProgressBarExtensions_InitMetaData

```
void RTKAngledProgressBarExtensions_InitMetaData( string behaviorType, string structType )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rui_behaviors/rtk_angled_progressbar_extensions.nut`

<a id="RTKAngledProgressBarExtensions_OnDestroy"></a>
### RTKAngledProgressBarExtensions_OnDestroy

```
void RTKAngledProgressBarExtensions_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rui_behaviors/rtk_angled_progressbar_extensions.nut`

<a id="RTKAngledProgressBarExtensions_OnInitialize"></a>
### RTKAngledProgressBarExtensions_OnInitialize

```
void RTKAngledProgressBarExtensions_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rui_behaviors/rtk_angled_progressbar_extensions.nut`

<a id="RTKAngledProgressBarExtensions_PrepareAnimations"></a>
### RTKAngledProgressBarExtensions_PrepareAnimations

```
void RTKAngledProgressBarExtensions_PrepareAnimations( rtk_behavior self, RTKAngledProgressBarExtensions_Struct state )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rui_behaviors/rtk_angled_progressbar_extensions.nut`

<a id="RTKAngledProgressBarExtensions_Properties"></a>
### RTKAngledProgressBarExtensions_Properties

```
struct RTKAngledProgressBarExtensions_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/rui_behaviors/rtk_angled_progressbar_extensions.nut`

```
rtk_panel progressBar0
rtk_behavior progressBarBehavior0
rtk_behavior progressBarAnimator0
rtk_panel progressBar1
rtk_behavior progressBarBehavior1
rtk_behavior progressBarAnimator1
bool animate
bool prime
bool skipToEnd
bool onlyAnimateOnce
float startValue
float endValue
array< float > minValues
array< float > maxValues
```

<a id="RTKAngledProgressBarExtensions_ShowOldProgress"></a>
### RTKAngledProgressBarExtensions_ShowOldProgress

```
void RTKAngledProgressBarExtensions_ShowOldProgress( rtk_behavior self, RTKAngledProgressBarExtensions_Struct state )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rui_behaviors/rtk_angled_progressbar_extensions.nut`

<a id="RTKAngledProgressBarExtensions_Struct"></a>
### RTKAngledProgressBarExtensions_Struct

```
struct RTKAngledProgressBarExtensions_Struct
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/rui_behaviors/rtk_angled_progressbar_extensions.nut`

```
bool animate = false
bool prime = false
bool skipToEnd = false
bool onlyAnimateOnce = false
float startValue = 0.0
float endValue = 1.0
int startValueInt = 0
int endValueInt = 0
array< float > minValues = []
array< float > maxValues = []
array<void functionref( rtk_behavior angledProgressBarExtensions, RTKAngledProgressBarExtensions_Tween tween ) > animationStartedCallbacks
array<void functionref( rtk_behavior angledProgressBarExtensions, RTKAngledProgressBarExtensions_Tween tween ) > animationFinishedCallbacks
```

<a id="RTKAngledProgressBarExtensions_Tween"></a>
### RTKAngledProgressBarExtensions_Tween

```
struct RTKAngledProgressBarExtensions_Tween
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/rui_behaviors/rtk_angled_progressbar_extensions.nut`

```
rtk_behavior animator
int onStartedListenerID
int onFinishedListenerID
float startValue = 0.0
float endValue = 0.0
float delay = 0.0
float duration = 0.0
string animationName = " "
string soundName = ""
int tweenIndex = 0
void functionref( rtk_behavior angledProgressBarExtensions, RTKAngledProgressBarExtensions_Tween tween ) animationStartedCallback
void functionref( rtk_behavior angledProgressBarExtensions, RTKAngledProgressBarExtensions_Tween tween ) animationFinishedCallback
```

<a id="RTKAnim_SetAnimationDuration"></a>
### RTKAnim_SetAnimationDuration

```
void RTKAnim_SetAnimationDuration( rtk_behavior animator, string animName, float duration )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_utility.nut`

<a id="RTKAnim_SetAnimationPropertyValue"></a>
### RTKAnim_SetAnimationPropertyValue

```
void RTKAnim_SetAnimationPropertyValue( rtk_behavior animator, string animName, string propertyName, float value )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_utility.nut`

<a id="RTKAnimatorAutoPlay_InitMetaData"></a>
### RTKAnimatorAutoPlay_InitMetaData

```
void RTKAnimatorAutoPlay_InitMetaData( string behaviorType, string structType )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_animator_autoplay.nut`

<a id="RTKAnimatorAutoPlay_OnEnable"></a>
### RTKAnimatorAutoPlay_OnEnable

```
void RTKAnimatorAutoPlay_OnEnable( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_animator_autoplay.nut`

<a id="RTKAnimatorAutoPlay_Properties"></a>
### RTKAnimatorAutoPlay_Properties

```
struct RTKAnimatorAutoPlay_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/rtk_animator_autoplay.nut`

```
string animation
```

<a id="RTKAnimatorStates_InitMetaData"></a>
### RTKAnimatorStates_InitMetaData

```
void RTKAnimatorStates_InitMetaData( string behaviorType, string structType )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_animator_states.nut`

<a id="RTKAnimatorStates_OnEnable"></a>
### RTKAnimatorStates_OnEnable

```
void RTKAnimatorStates_OnEnable( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_animator_states.nut`

<a id="RTKAnimatorStates_Properties"></a>
### RTKAnimatorStates_Properties

```
struct RTKAnimatorStates_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/rtk_animator_states.nut`

```
int state
array<string> animations
```

<a id="RTKApexCupCard"></a>
### RTKApexCupCard

```
struct RTKApexCupCard
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/rtk_gamemode_apex_cups.nut`

```
SettingsAssetGUID apexCup
SettingsAssetGUID calEvent
int state
int lockState
asset rankIcon
bool rankTextOffset
```

<a id="RTKApexCupCardController_InitMetaData"></a>
### RTKApexCupCardController_InitMetaData

```
void RTKApexCupCardController_InitMetaData( string behaviorType, string structType )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/rtk_apex_cup_card_controller.nut`

<a id="RTKApexCupCardController_OnInitialize"></a>
### RTKApexCupCardController_OnInitialize

```
void RTKApexCupCardController_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/rtk_apex_cup_card_controller.nut`

<a id="RTKApexCupCardController_Properties"></a>
### RTKApexCupCardController_Properties

```
struct RTKApexCupCardController_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/rtk_apex_cup_card_controller.nut`

```
SettingsAssetGUID apexCup
SettingsAssetGUID calEvent
int lockState
rtk_behavior timer
```

<a id="RTKApexCupGetPlayerTierData"></a>
### RTKApexCupGetPlayerTierData

```
void RTKApexCupGetPlayerTierData( rtk_behavior self, SettingsAssetGUID cupId )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/rtk_apex_cup_menu.nut`

<a id="RTKApexCupHistory_GetHistoryData"></a>
### RTKApexCupHistory_GetHistoryData

```
RTKApexCupHistoryModel RTKApexCupHistory_GetHistoryData(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/tabs/rtk_apex_cup_history.nut`

<a id="RTKApexCupHistory_GetPlayerBreakdownData"></a>
### RTKApexCupHistory_GetPlayerBreakdownData

```
array< RTKPlayerDataModel > RTKApexCupHistory_GetPlayerBreakdownData( rtk_behavior self, CupEntry cupEntryData, int matchIndex )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/tabs/rtk_apex_cup_history.nut`

<a id="RTKApexCupHistory_OnDestroy"></a>
### RTKApexCupHistory_OnDestroy

```
void RTKApexCupHistory_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/tabs/rtk_apex_cup_history.nut`

<a id="RTKApexCupHistory_OnInitialize"></a>
### RTKApexCupHistory_OnInitialize

```
void RTKApexCupHistory_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/tabs/rtk_apex_cup_history.nut`

<a id="RTKApexCupHistory_Properties"></a>
### RTKApexCupHistory_Properties

```
struct RTKApexCupHistory_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/tabs/rtk_apex_cup_history.nut`

```
rtk_panel buttonList
rtk_behavior reRollButton
```

<a id="RTKApexCupHistory_RegisterOrRerollComplete"></a>
### RTKApexCupHistory_RegisterOrRerollComplete

```
void RTKApexCupHistory_RegisterOrRerollComplete(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/tabs/rtk_apex_cup_history.nut`

<a id="RTKApexCupHistoryModel"></a>
### RTKApexCupHistoryModel

```
struct RTKApexCupHistoryModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/tabs/rtk_apex_cup_history.nut`

```
array< RTKApexCupMatchesInfo > infoList
array< RTKPlayerDataModel > playerDataList
SettingsAssetGUID apexCup
RTKApexCupTierInfo& tierInfo
int position = -1
int totalPoints = -1
int totalMatches = 0
int matchesCompleted = 0
int selectedIdx = 0
int endTime = 0
string noMatchesText = " "
bool showRerollButton = false
string rerollButtonText = ""
int outScore = 0
int lastMatchIndex = -1
int totalMatchCount = 0
```

<a id="RTKApexCupLeaderboard_OnDestroy"></a>
### RTKApexCupLeaderboard_OnDestroy

```
void RTKApexCupLeaderboard_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/tabs/rtk_apex_cup_leaderboard.nut`

<a id="RTKApexCupLeaderboard_OnInitialize"></a>
### RTKApexCupLeaderboard_OnInitialize

```
void RTKApexCupLeaderboard_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/tabs/rtk_apex_cup_leaderboard.nut`

<a id="RTKApexCupLeaderboard_Properties"></a>
### RTKApexCupLeaderboard_Properties

```
struct RTKApexCupLeaderboard_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/tabs/rtk_apex_cup_leaderboard.nut`

```
rtk_panel LeaderBoardRowsList
rtk_behavior infoButton
```

<a id="RTKApexCupLeaderboard_UpdateLeaderboard"></a>
### RTKApexCupLeaderboard_UpdateLeaderboard

```
void RTKApexCupLeaderboard_UpdateLeaderboard( SettingsAssetGUID cupID, int start, array<CupLeaderboardEntry> entries )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/tabs/rtk_apex_cup_leaderboard.nut`

<a id="RTKApexCupLeaderboardModel"></a>
### RTKApexCupLeaderboardModel

```
struct RTKApexCupLeaderboardModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/tabs/rtk_apex_cup_leaderboard.nut`

```
int cupCalEvent = ASSET_SETTINGS_UNIQUE_ID_INVALID
SettingsAssetGUID apexCup
array < RTKApexCupLeaderboardRow > rows
int selectedIdx = 0
int showStatTable = -1
string headerString = ""
RTKApexCupTierInfo& tierInfo
```

<a id="RTKApexCupLeaderboardRow"></a>
### RTKApexCupLeaderboardRow

```
struct RTKApexCupLeaderboardRow
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/tabs/rtk_apex_cup_leaderboard.nut`

```
string playerUID = ""
string hardware = ""
string name = " "
string points = " "
int placement = -1
int index = -1
array <RTKSummaryBreakdownRowModel> squadStats
```

<a id="RTKApexCupMatchesInfo"></a>
### RTKApexCupMatchesInfo

```
struct RTKApexCupMatchesInfo
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/tabs/rtk_apex_cup_history.nut`

```
bool completed
int score
int matchNumber
```

<a id="RTKApexCupProgressTracker_OnInitialize"></a>
### RTKApexCupProgressTracker_OnInitialize

```
void RTKApexCupProgressTracker_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/rtk_apex_cup_progress_tracker.nut`

<a id="RTKApexCupProgressTracker_Properties"></a>
### RTKApexCupProgressTracker_Properties

```
struct RTKApexCupProgressTracker_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/rtk_apex_cup_progress_tracker.nut`

```
string title
int currentPoints = 0
int targetPoints = 0
asset cupEmblem
```

<a id="RTKApexCupsModel"></a>
### RTKApexCupsModel

```
struct RTKApexCupsModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/rtk_gamemode_apex_cups.nut`

```
array< RTKApexCupCard > activeList
array< RTKApexCupCard > finishedList
bool loading = true
```

<a id="RTKApexCupsOverview_GetCupID"></a>
### RTKApexCupsOverview_GetCupID

```
SettingsAssetGUID RTKApexCupsOverview_GetCupID(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/rtk_apex_cup_overview.nut`

<a id="RTKApexCupsOverview_InitMetaData"></a>
### RTKApexCupsOverview_InitMetaData

```
void RTKApexCupsOverview_InitMetaData( string behaviorType, string structType )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/rtk_apex_cup_overview.nut`

<a id="RTKApexCupsOverview_OnDestroy"></a>
### RTKApexCupsOverview_OnDestroy

```
void RTKApexCupsOverview_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/rtk_apex_cup_overview.nut`

<a id="RTKApexCupsOverview_OnInitialize"></a>
### RTKApexCupsOverview_OnInitialize

```
void RTKApexCupsOverview_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/rtk_apex_cup_overview.nut`

<a id="RTKApexCupsOverview_OnRegisterPressed"></a>
### RTKApexCupsOverview_OnRegisterPressed

```
void RTKApexCupsOverview_OnRegisterPressed( rtk_behavior self, entity player, SettingsAssetGUID cupID )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/rtk_apex_cup_overview.nut`

<a id="RTKApexCupsOverview_Properties"></a>
### RTKApexCupsOverview_Properties

```
struct RTKApexCupsOverview_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/rtk_apex_cup_overview.nut`

```
rtk_behavior optInButton
rtk_behavior matchHistoryButton
rtk_behavior infoButton
```

<a id="RTKApexCupsOverview_SetCup"></a>
### RTKApexCupsOverview_SetCup

```
void RTKApexCupsOverview_SetCup( SettingsAssetGUID cupId )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/rtk_apex_cup_overview.nut`

<a id="RTKApexCupTierInfo"></a>
### RTKApexCupTierInfo

```
struct RTKApexCupTierInfo
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/rtk_apex_cup_menu.nut`

```
int currentPoints = -1
int targetPoints = -1
int positionPercentage = -1
int tierIndex = -1
int lowerBounds = -1
bool isTop100 = false
SettingsAssetGUID apexCup
```

<a id="RTKApexPacksGiftButtonData"></a>
### RTKApexPacksGiftButtonData

```
struct RTKApexPacksGiftButtonData
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/store/apex_packs/rtk_apex_packs_panel_controller.nut`

```
bool visible
int state
bool interactive
string title
string description
string notification
bool notificationVisible
```

<a id="RTKApexPacksOpenPackButtonData"></a>
### RTKApexPacksOpenPackButtonData

```
struct RTKApexPacksOpenPackButtonData
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/store/apex_packs/rtk_apex_packs_panel_controller.nut`

```
string packCountText
string availablePacksText
string title
string description
asset icon
int state
```

<a id="RTKApexPacksPanel_ModelStruct"></a>
### RTKApexPacksPanel_ModelStruct

```
struct RTKApexPacksPanel_ModelStruct
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/store/apex_packs/rtk_apex_packs_panel_controller.nut`

```
bool visible = false
RTKApexPacksGiftButtonData& giftButtonData
RTKApexPacksPurchaseButtonData& purchaseButtonData
RTKApexPacksOpenPackButtonData& openPackButtonData
```

<a id="RTKApexPacksPanel_OnDestroy"></a>
### RTKApexPacksPanel_OnDestroy

```
void RTKApexPacksPanel_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/store/apex_packs/rtk_apex_packs_panel_controller.nut`

<a id="RTKApexPacksPanel_OnInitialize"></a>
### RTKApexPacksPanel_OnInitialize

```
void RTKApexPacksPanel_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/store/apex_packs/rtk_apex_packs_panel_controller.nut`

<a id="RTKApexPacksPanel_Properties"></a>
### RTKApexPacksPanel_Properties

```
struct RTKApexPacksPanel_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/store/apex_packs/rtk_apex_packs_panel_controller.nut`

```
rtk_behavior giftButton
rtk_behavior purchaseButton
rtk_behavior openPackButton
rtk_behavior moreInfoButton
```

<a id="RTKApexPacksPurchaseButtonData"></a>
### RTKApexPacksPurchaseButtonData

```
struct RTKApexPacksPurchaseButtonData
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/store/apex_packs/rtk_apex_packs_panel_controller.nut`

```
bool visible
int state
bool interactive
string title
string description
string notification
bool notificationVisible
```

<a id="RTKArmoryArtifactComponents_OnDestroy"></a>
### RTKArmoryArtifactComponents_OnDestroy

```
void RTKArmoryArtifactComponents_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/components/rtk_armory_artifact_components.nut`

<a id="RTKArmoryArtifactComponents_OnInitialize"></a>
### RTKArmoryArtifactComponents_OnInitialize

```
void RTKArmoryArtifactComponents_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/components/rtk_armory_artifact_components.nut`

<a id="RTKArmoryArtifactComponents_Properties"></a>
### RTKArmoryArtifactComponents_Properties

```
struct RTKArmoryArtifactComponents_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/armory/components/rtk_armory_artifact_components.nut`

```
int flavGUID
rtk_panel buttonsParentPanel
```

<a id="RTKArmoryButtonData"></a>
### RTKArmoryButtonData

```
struct RTKArmoryButtonData
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/armory/categories/rtk_armory_categories_controller.nut`

```
string name = ""
asset icon = $""
int count = 0
int flavGUID = 0
bool hasNew = false
string tooltipDesc = ""
```

<a id="RTKArmoryCategoriesPanel_OnDestroy"></a>
### RTKArmoryCategoriesPanel_OnDestroy

```
void RTKArmoryCategoriesPanel_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/categories/rtk_armory_categories_controller.nut`

<a id="RTKArmoryCategoriesPanel_OnInitialize"></a>
### RTKArmoryCategoriesPanel_OnInitialize

```
void RTKArmoryCategoriesPanel_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/categories/rtk_armory_categories_controller.nut`

<a id="RTKArmoryCategoriesPanel_Properties"></a>
### RTKArmoryCategoriesPanel_Properties

```
struct RTKArmoryCategoriesPanel_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/armory/categories/rtk_armory_categories_controller.nut`

```
rtk_panel arPanel
rtk_panel smgPanel
rtk_panel lmgPanel
rtk_panel marksmanPanel
rtk_panel sniperPanel
rtk_panel pistolPanel
rtk_panel shotgunPanel
rtk_panel ordnancePanel
```

<a id="RTKArmoryChallengeTrackButtonModel"></a>
### RTKArmoryChallengeTrackButtonModel

```
struct RTKArmoryChallengeTrackButtonModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/armory/rtk_armory_character_skins_controller.nut`

```
bool cosmeticHasChallenge
bool challengeIsTracked
```

<a id="RTKArmoryCharacterExecutionsScreen_OnDestroy"></a>
### RTKArmoryCharacterExecutionsScreen_OnDestroy

```
void RTKArmoryCharacterExecutionsScreen_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_armory_executions_controller.nut`

<a id="RTKArmoryCharacterExecutionsScreen_OnInitialize"></a>
### RTKArmoryCharacterExecutionsScreen_OnInitialize

```
void RTKArmoryCharacterExecutionsScreen_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_armory_executions_controller.nut`

<a id="RTKArmoryCharacterExecutionsScreen_Properties"></a>
### RTKArmoryCharacterExecutionsScreen_Properties

```
struct RTKArmoryCharacterExecutionsScreen_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/armory/rtk_armory_executions_controller.nut`

```
rtk_behavior cosmeticEquipScreenBehavior
```

<a id="RTKArmoryCharacterGarmentsScreen_OnDestroy"></a>
### RTKArmoryCharacterGarmentsScreen_OnDestroy

```
void RTKArmoryCharacterGarmentsScreen_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_armory_character_garments_controller.nut`

<a id="RTKArmoryCharacterGarmentsScreen_OnInitialize"></a>
### RTKArmoryCharacterGarmentsScreen_OnInitialize

```
void RTKArmoryCharacterGarmentsScreen_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_armory_character_garments_controller.nut`

<a id="RTKArmoryCharacterGarmentsScreen_Properties"></a>
### RTKArmoryCharacterGarmentsScreen_Properties

```
struct RTKArmoryCharacterGarmentsScreen_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/armory/rtk_armory_character_garments_controller.nut`

```
rtk_behavior cosmeticEquipScreenBehavior
```

<a id="RTKArmoryCharacterIntrosScreen_OnDestroy"></a>
### RTKArmoryCharacterIntrosScreen_OnDestroy

```
void RTKArmoryCharacterIntrosScreen_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_armory_intros_controller.nut`

<a id="RTKArmoryCharacterIntrosScreen_OnInitialize"></a>
### RTKArmoryCharacterIntrosScreen_OnInitialize

```
void RTKArmoryCharacterIntrosScreen_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_armory_intros_controller.nut`

<a id="RTKArmoryCharacterIntrosScreen_Properties"></a>
### RTKArmoryCharacterIntrosScreen_Properties

```
struct RTKArmoryCharacterIntrosScreen_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/armory/rtk_armory_intros_controller.nut`

```
rtk_behavior cosmeticEquipScreenBehavior
```

<a id="RTKArmoryCharacterSkinsScreen_OnDestroy"></a>
### RTKArmoryCharacterSkinsScreen_OnDestroy

```
void RTKArmoryCharacterSkinsScreen_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_armory_character_skins_controller.nut`

<a id="RTKArmoryCharacterSkinsScreen_OnInitialize"></a>
### RTKArmoryCharacterSkinsScreen_OnInitialize

```
void RTKArmoryCharacterSkinsScreen_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_armory_character_skins_controller.nut`

<a id="RTKArmoryCharacterSkinsScreen_Properties"></a>
### RTKArmoryCharacterSkinsScreen_Properties

```
struct RTKArmoryCharacterSkinsScreen_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/armory/rtk_armory_character_skins_controller.nut`

```
rtk_behavior cosmeticEquipScreenBehavior
rtk_panel ultimatePlusBPButton
rtk_behavior trackChallengeButtonBehavior
```

<a id="RTKArmoryDeathbox_OnDestroy"></a>
### RTKArmoryDeathbox_OnDestroy

```
void RTKArmoryDeathbox_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/components/rtk_armory_deathbox.nut`

<a id="RTKArmoryDeathbox_OnInitialize"></a>
### RTKArmoryDeathbox_OnInitialize

```
void RTKArmoryDeathbox_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/components/rtk_armory_deathbox.nut`

<a id="RTKArmoryDeathbox_Properties"></a>
### RTKArmoryDeathbox_Properties

```
struct RTKArmoryDeathbox_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/armory/components/rtk_armory_deathbox.nut`

```
int flavGUID
rtk_behavior buttonBehavior
```

<a id="RTKArmoryKnockFXScreen_OnDestroy"></a>
### RTKArmoryKnockFXScreen_OnDestroy

```
void RTKArmoryKnockFXScreen_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_armory_knock_fx_controller.nut`

<a id="RTKArmoryKnockFXScreen_OnInitialize"></a>
### RTKArmoryKnockFXScreen_OnInitialize

```
void RTKArmoryKnockFXScreen_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_armory_knock_fx_controller.nut`

<a id="RTKArmoryKnockFXScreen_Properties"></a>
### RTKArmoryKnockFXScreen_Properties

```
struct RTKArmoryKnockFXScreen_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/armory/rtk_armory_knock_fx_controller.nut`

```
rtk_behavior cosmeticEquipScreenBehavior
```

<a id="RTKArmoryMeleeAddons_OnDestroy"></a>
### RTKArmoryMeleeAddons_OnDestroy

```
void RTKArmoryMeleeAddons_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/components/rtk_armory_melee_addons.nut`

<a id="RTKArmoryMeleeAddons_OnInitialize"></a>
### RTKArmoryMeleeAddons_OnInitialize

```
void RTKArmoryMeleeAddons_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/components/rtk_armory_melee_addons.nut`

<a id="RTKArmoryMeleeAddons_Properties"></a>
### RTKArmoryMeleeAddons_Properties

```
struct RTKArmoryMeleeAddons_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/armory/components/rtk_armory_melee_addons.nut`

```
int flavGUID
rtk_behavior addonsListBinder
```

<a id="RTKArmoryMeleeSkinsScreen_OnDestroy"></a>
### RTKArmoryMeleeSkinsScreen_OnDestroy

```
void RTKArmoryMeleeSkinsScreen_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_armory_melee_skins_controller.nut`

<a id="RTKArmoryMeleeSkinsScreen_OnInitialize"></a>
### RTKArmoryMeleeSkinsScreen_OnInitialize

```
void RTKArmoryMeleeSkinsScreen_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_armory_melee_skins_controller.nut`

<a id="RTKArmoryMeleeSkinsScreen_Properties"></a>
### RTKArmoryMeleeSkinsScreen_Properties

```
struct RTKArmoryMeleeSkinsScreen_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/armory/rtk_armory_melee_skins_controller.nut`

```
rtk_behavior cosmeticEquipScreenBehavior
rtk_panel upgradeButton
rtk_panel customizeButton
```

<a id="RTKArmoryMorePanel_OnInitialize"></a>
### RTKArmoryMorePanel_OnInitialize

```
void RTKArmoryMorePanel_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/more/rtk_armory_more_controller.nut`

<a id="RTKArmoryMorePanel_Properties"></a>
### RTKArmoryMorePanel_Properties

```
struct RTKArmoryMorePanel_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/armory/more/rtk_armory_more_controller.nut`

```
rtk_panel healthInjectorPanel
rtk_panel shieldCellPanel
rtk_panel shieldBatteryPanel
rtk_panel phoenixKidPanel
rtk_panel transitionsPanel
rtk_panel musicPanel
rtk_panel skydiveTrailsPanel
```

<a id="RTKArmoryOrdnancesScreen_OnDestroy"></a>
### RTKArmoryOrdnancesScreen_OnDestroy

```
void RTKArmoryOrdnancesScreen_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_armory_ordnances_controller.nut`

<a id="RTKArmoryOrdnancesScreen_OnInitialize"></a>
### RTKArmoryOrdnancesScreen_OnInitialize

```
void RTKArmoryOrdnancesScreen_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_armory_ordnances_controller.nut`

<a id="RTKArmoryOrdnancesScreen_Properties"></a>
### RTKArmoryOrdnancesScreen_Properties

```
struct RTKArmoryOrdnancesScreen_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/armory/rtk_armory_ordnances_controller.nut`

```
rtk_behavior cosmeticEquipScreenBehavior
int weaponGUID
```

<a id="RTKArmoryTopWeapons_OnDestroy"></a>
### RTKArmoryTopWeapons_OnDestroy

```
void RTKArmoryTopWeapons_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/components/rtk_armory_top_weapons.nut`

<a id="RTKArmoryTopWeapons_OnEnable"></a>
### RTKArmoryTopWeapons_OnEnable

```
void RTKArmoryTopWeapons_OnEnable( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/components/rtk_armory_top_weapons.nut`

<a id="RTKArmoryTopWeapons_OnInitialize"></a>
### RTKArmoryTopWeapons_OnInitialize

```
void RTKArmoryTopWeapons_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/components/rtk_armory_top_weapons.nut`

<a id="RTKArmoryTopWeapons_Properties"></a>
### RTKArmoryTopWeapons_Properties

```
struct RTKArmoryTopWeapons_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/armory/components/rtk_armory_top_weapons.nut`

```
array< rtk_panel > topLevel
array< rtk_panel > topProgress
rtk_behavior pagination
```

<a id="RTKArmoryWeaponSkinsScreen_OnDestroy"></a>
### RTKArmoryWeaponSkinsScreen_OnDestroy

```
void RTKArmoryWeaponSkinsScreen_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_armory_weapon_skins_controller.nut`

<a id="RTKArmoryWeaponSkinsScreen_OnInitialize"></a>
### RTKArmoryWeaponSkinsScreen_OnInitialize

```
void RTKArmoryWeaponSkinsScreen_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_armory_weapon_skins_controller.nut`

<a id="RTKArmoryWeaponSkinsScreen_Properties"></a>
### RTKArmoryWeaponSkinsScreen_Properties

```
struct RTKArmoryWeaponSkinsScreen_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/armory/rtk_armory_weapon_skins_controller.nut`

```
rtk_behavior cosmeticEquipScreenBehavior
```

<a id="RTKArray_GetFloatArray"></a>
### RTKArray_GetFloatArray

```
array< float > RTKArray_GetFloatArray( rtk_array inArray )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_utility.nut`

<a id="RTKArray_GetIntArray"></a>
### RTKArray_GetIntArray

```
array< int > RTKArray_GetIntArray( rtk_array inArray )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_utility.nut`

<a id="RTKAutoCrossfader_InitMetaData"></a>
### RTKAutoCrossfader_InitMetaData

```
void RTKAutoCrossfader_InitMetaData( string behaviorType, string structType )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_auto_crossfader.nut`

<a id="RTKAutoCrossfader_OnDestroy"></a>
### RTKAutoCrossfader_OnDestroy

```
void RTKAutoCrossfader_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_auto_crossfader.nut`

<a id="RTKAutoCrossfader_OnInitialize"></a>
### RTKAutoCrossfader_OnInitialize

```
void RTKAutoCrossfader_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_auto_crossfader.nut`

<a id="RTKAutoCrossfader_Properties"></a>
### RTKAutoCrossfader_Properties

```
struct RTKAutoCrossfader_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/rtk_auto_crossfader.nut`

```
rtk_behavior imageFader
```

<a id="RTKAutoCrossfaderImageModel"></a>
### RTKAutoCrossfaderImageModel

```
struct RTKAutoCrossfaderImageModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/rtk_auto_crossfader.nut`

```
asset image
bool active
```

<a id="RTKBadge_OnDrawBegin"></a>
### RTKBadge_OnDrawBegin

```
void RTKBadge_OnDrawBegin( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_badge.nut`

<a id="RTKBadge_OnInitialize"></a>
### RTKBadge_OnInitialize

```
void RTKBadge_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_badge.nut`

<a id="RTKBadge_Properties"></a>
### RTKBadge_Properties

```
struct RTKBadge_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/rtk_badge.nut`

```
asset badgeRuiAsset
asset imageAsset
int tier
```

<a id="RTKBadgeDisplayModel"></a>
### RTKBadgeDisplayModel

```
struct RTKBadgeDisplayModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/post_game/progression/rtk_postgame_progression_controller.nut`

```
RTKBadgeModel& badge
string badgeTitle
string badgeDescription
string badgeType
```

<a id="RTKBadgeModel"></a>
### RTKBadgeModel

```
struct RTKBadgeModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/player_stats/rtk_stats_screen_controller.nut`

```
asset badgeRuiAsset
asset imageAsset
int tier
```

<a id="RTKBaseEventLandingPageModel"></a>
### RTKBaseEventLandingPageModel

```
struct RTKBaseEventLandingPageModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/events/rtk_base_event_landing_page_controller.nut`

```
RTKBaseEventLandingTitleData& titleData
RTKBaseEventLandingSubtitleData& subtitleData
asset titleImage
int endTime
```

<a id="RTKBaseEventLandingPanel_OnDestroy"></a>
### RTKBaseEventLandingPanel_OnDestroy

```
void RTKBaseEventLandingPanel_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/rtk_base_event_landing_page_controller.nut`

<a id="RTKBaseEventLandingPanel_OnInitialize"></a>
### RTKBaseEventLandingPanel_OnInitialize

```
void RTKBaseEventLandingPanel_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/rtk_base_event_landing_page_controller.nut`

<a id="RTKBaseEventLandingPanel_Properties"></a>
### RTKBaseEventLandingPanel_Properties

```
struct RTKBaseEventLandingPanel_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/events/rtk_base_event_landing_page_controller.nut`

```
rtk_panel buttonsPanel
```

<a id="RTKBaseEventModel"></a>
### RTKBaseEventModel

```
struct RTKBaseEventModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/events/rtk_events_panel_controller.nut`

```
string name
string remainingDays
int titleEndTimestamp
string titleCounterLocalizationString
vector titleCounterColor
asset mainIcon
string nextSection
string prevSection
SettingsAssetGUID calEventBase
```

<a id="RTKBattlepass_InitializeMenuPanel"></a>
### RTKBattlepass_InitializeMenuPanel

```
void RTKBattlepass_InitializeMenuPanel( var panel, int passType = -1 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_controller.nut`

<a id="RTKBattlepassCarouselController_AdvanceCarousel"></a>
### RTKBattlepassCarouselController_AdvanceCarousel

```
void RTKBattlepassCarouselController_AdvanceCarousel( rtk_behavior self, int direction = 1 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_carousel_controller.nut`

<a id="RTKBattlepassCarouselController_InitMetaData"></a>
### RTKBattlepassCarouselController_InitMetaData

```
void RTKBattlepassCarouselController_InitMetaData( string behaviorType, string structType )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_carousel_controller.nut`

<a id="RTKBattlepassCarouselController_ModelStruct"></a>
### RTKBattlepassCarouselController_ModelStruct

```
struct RTKBattlepassCarouselController_ModelStruct
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_carousel_controller.nut`

<a id="RTKBattlepassCarouselController_OnDestroy"></a>
### RTKBattlepassCarouselController_OnDestroy

```
void RTKBattlepassCarouselController_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_carousel_controller.nut`

<a id="RTKBattlepassCarouselController_OnInitialize"></a>
### RTKBattlepassCarouselController_OnInitialize

```
void RTKBattlepassCarouselController_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_carousel_controller.nut`

<a id="RTKBattlepassCarouselController_Properties"></a>
### RTKBattlepassCarouselController_Properties

```
struct RTKBattlepassCarouselController_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_carousel_controller.nut`

```
rtk_behavior button
int passType = 0
```

<a id="RTKBattlepassCarouselInfo"></a>
### RTKBattlepassCarouselInfo

```
struct RTKBattlepassCarouselInfo
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_carousel_controller.nut`

```
string name = ""
string description = ""
asset image = $""
string imageName
array<float> progress
bool showProgress
string linkType
string link
array<string> linkData
string fromPageId
string trackingId = ""
int carouselIndex
int messageType
```

<a id="RTKBattlepassControllerPanel_GetChallengeType"></a>
### RTKBattlepassControllerPanel_GetChallengeType

```
string RTKBattlepassControllerPanel_GetChallengeType( int passType )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_controller.nut`

<a id="RTKBattlepassControllerPanel_InitMetaData"></a>
### RTKBattlepassControllerPanel_InitMetaData

```
void RTKBattlepassControllerPanel_InitMetaData( string behaviorType, string structType )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_controller.nut`

<a id="RTKBattlepassControllerPanel_ModelStruct"></a>
### RTKBattlepassControllerPanel_ModelStruct

```
struct RTKBattlepassControllerPanel_ModelStruct
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_controller.nut`

```
int endTime = 0
int navigationRoot = 0
bool isControllerActive = false
bool isDpadActive = false
bool isExpanded = false
bool viewMode = false
bool showRightContentHints = true
string description = ""
string trackNavHintText = ""
string trackNavTierHintText = ""
string trackNavRewardsText = ""
string motdSubtext = ""
int trackVisibleChaseItems = 2
int trackVisibleLevels = 9
int viewingTrack = -1
RTKBattlepassCarouselInfo& carouselInfo
asset prefabItemTrack = $""
asset prefabItemChase = $""
array< RTKBattlepassTrackLevelStruct > trackLevels
array< RTKBattlepassTrackItemStruct > trackItems
array< RTKBattlepassTrackLevelStruct > chaseLevels
array< RTKBattlepassTrackItemStruct > chaseItems
array< RTKBattlepassTrackItemStruct > trackItemsBadge
array< RTKBattlepassTrackItemStruct > chaseItemsBadge
vector bpv2bgsliceColor1
vector bpv2bgsliceColor2
bool enableBadges = false
bool enableTrackExplanation = false
bool enablePurchaseButton = false
bool enableBuyLevelsButton = false
bool enableStatsButton = false
string purchaseButtonText = ""
bool enableChallengesButton = false
bool enableLevelSummary = false
bool enableLegendLevelSummary = false
bool enableCarousel = false
string trackExplanation = ""
int passType = -1
```

<a id="RTKBattlepassControllerPanel_OnDestroy"></a>
### RTKBattlepassControllerPanel_OnDestroy

```
void RTKBattlepassControllerPanel_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_controller.nut`

<a id="RTKBattlepassControllerPanel_OnInitialize"></a>
### RTKBattlepassControllerPanel_OnInitialize

```
void RTKBattlepassControllerPanel_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_controller.nut`

<a id="RTKBattlepassControllerPanel_OnPreDestroy"></a>
### RTKBattlepassControllerPanel_OnPreDestroy

```
void RTKBattlepassControllerPanel_OnPreDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_controller.nut`

<a id="RTKBattlepassControllerPanel_Properties"></a>
### RTKBattlepassControllerPanel_Properties

```
struct RTKBattlepassControllerPanel_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_controller.nut`

```
rtk_behavior badgeViewButton
rtk_behavior legendBadgeViewButton
rtk_behavior purchaseButton
rtk_behavior challengeButton
rtk_behavior statsButton
rtk_behavior pagination
rtk_behavior motdCursorInteract
rtk_behavior trackSelectorCursorInteract
rtk_behavior carousel
rtk_behavior selectorDirectionalNav
rtk_behavior trackDirectionalNav
rtk_panel inspectDetails
rtk_panel trackItemsGrid
rtk_panel trackItemsGrid2
rtk_panel trackSelectorsGrid
rtk_behavior trackSelectorsListBinder
rtk_panel prizeTrackContainer
bool expandingEnabledController = false
bool expandingEnabledDnavOnly = false
bool expandingEnabledKeyboard = false
bool directionalNavEnabled = false
int passType = -1
```

<a id="RTKBattlepassMoreInfo_OnDestroy"></a>
### RTKBattlepassMoreInfo_OnDestroy

```
void RTKBattlepassMoreInfo_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_more_info_controller.nut`

<a id="RTKBattlepassMoreInfo_OnInitialize"></a>
### RTKBattlepassMoreInfo_OnInitialize

```
void RTKBattlepassMoreInfo_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_more_info_controller.nut`

<a id="RTKBattlepassMoreInfo_Properties"></a>
### RTKBattlepassMoreInfo_Properties

```
struct RTKBattlepassMoreInfo_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_more_info_controller.nut`

```
rtk_behavior purchaseButton
rtk_behavior battlepassButton
```

<a id="RTKBattlepassMoreInfoInstantData"></a>
### RTKBattlepassMoreInfoInstantData

```
struct RTKBattlepassMoreInfoInstantData
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_more_info_controller.nut`

```
string packString
array<asset> rewardIcons
array<string> rewardStrings
array<RTKBattlepassMoreInfoRowData> rewardRows
bool unlockAllLegends
```

<a id="RTKBattlepassMoreInfoModel"></a>
### RTKBattlepassMoreInfoModel

```
struct RTKBattlepassMoreInfoModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_more_info_controller.nut`

```
asset seasonLogo = $""
string seasonName = ""
string timeRemainingText = ""
string taxNoticeMessage = ""
vector mainColor = < 0, 0, 0>
bool canUpgrade = false
bool hasDiscount = false
bool showPurchaseButton = true
bool isPlayStation = false
array< RTKBattlepassMoreInfoPanelData > panels
```

<a id="RTKBattlepassMoreInfoPanelData"></a>
### RTKBattlepassMoreInfoPanelData

```
struct RTKBattlepassMoreInfoPanelData
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_more_info_controller.nut`

```
vector panelTint = < 1, 1, 1>
int panelWidth = 0
asset panelBackground = $""
asset rewardImage = $""
int rewardImageHeight = 0
int rewardImageWidth = 0
int rewardImageOffsetY = 0
int orderNumber = 0
string description = ""
string bottomTitle = ""
string priceString = ""
string originalPriceString = ""
bool hasPrice = false
bool hasDiscount = false
bool hasInstantRewards = false
bool hasUpgradeText = false
array<RTKBattlepassMoreInfoRowData> rows
RTKBattlepassMoreInfoInstantData &instantRewards
```

<a id="RTKBattlepassMoreInfoRowData"></a>
### RTKBattlepassMoreInfoRowData

```
struct RTKBattlepassMoreInfoRowData
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_more_info_controller.nut`

```
bool hasIcon = false
bool hasLongText = false
asset icon = $""
string rowtext = " "
```

<a id="RTKBattlepassPrestigeStruct"></a>
### RTKBattlepassPrestigeStruct

```
struct RTKBattlepassPrestigeStruct
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_controller.nut`

```
bool hasPrestige = false
string tier
string totalLevelsEarned
string totalXPEarned
```

<a id="RTKBattlepassProgressModel"></a>
### RTKBattlepassProgressModel

```
struct RTKBattlepassProgressModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/player_stats/rtk_stats_screen_controller.nut`

```
RTKBadgeModel& badge1
RTKBadgeModel& badge2
bool isDoubleBadges
```

<a id="RTKBattlepassPurchasePanel_InitMetaData"></a>
### RTKBattlepassPurchasePanel_InitMetaData

```
void RTKBattlepassPurchasePanel_InitMetaData( string behaviorType, string structType )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_purchase_controller.nut`

<a id="RTKBattlepassPurchasePanel_ModelStruct"></a>
### RTKBattlepassPurchasePanel_ModelStruct

```
struct RTKBattlepassPurchasePanel_ModelStruct
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_purchase_controller.nut`

```
bool showPremiumTab = true
bool userCanUpgradePass = false
bool showUltimateTab = false
bool showUltimatePlusTab = false
int bpOwnershipTier = eBattlePassV2OwnershipTier.INVALID
bool hasDiscount = false
bool tabDisplaysDiscount = true
bool isPlayStation = false
bool enablePurchaseButtons = true
bool enableGiftPurchaseButtons = true
bool giftPurchaseButtonInteractive = false
bool userHasPremiumPass = false
string priceStringPremium = ""
string priceStringUltimate = ""
string originalPriceStringUltimate = ""
string priceStringUltimatePlus = ""
string originalPriceStringUltimatePlus = ""
string taxNoticeMessage = ""
asset premiumBG = $""
asset premiumFeaturedSkins = $""
asset premiumItemsLeft = $""
asset premiumItemsRight = $""
asset ultimateBG = $""
asset ultimateFeaturedSkins = $""
asset ultimateItemsLeft = $""
asset ultimateItemsRight = $""
asset ultimatePlusBG = $""
asset ultimatePlusFeaturedSkins = $""
asset ultimatePlusItemsLeft = $""
string ultimatePlusVideo = $""
vector glowColor = <0, 0, 0>
vector barColor = <0, 0, 0>
```

<a id="RTKBattlepassPurchasePanel_OnDestroy"></a>
### RTKBattlepassPurchasePanel_OnDestroy

```
void RTKBattlepassPurchasePanel_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_purchase_controller.nut`

<a id="RTKBattlepassPurchasePanel_OnInitialize"></a>
### RTKBattlepassPurchasePanel_OnInitialize

```
void RTKBattlepassPurchasePanel_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_purchase_controller.nut`

<a id="RTKBattlepassPurchasePanel_Properties"></a>
### RTKBattlepassPurchasePanel_Properties

```
struct RTKBattlepassPurchasePanel_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_purchase_controller.nut`

```
rtk_behavior purchasePremiumButton
rtk_behavior giftPremiumButton
rtk_behavior purchaseUltimateButton
rtk_behavior purchaseUltimatePlusButton
rtk_behavior moreInfoButton
rtk_behavior tabController
```

<a id="RTKBattlePassRewardButton_InitMetaData"></a>
### RTKBattlePassRewardButton_InitMetaData

```
void RTKBattlePassRewardButton_InitMetaData( string behaviorType, string structType )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rui_behaviors/rtk_battlepass_reward_button.nut`

<a id="RTKBattlePassRewardButton_OnDrawBegin"></a>
### RTKBattlePassRewardButton_OnDrawBegin

```
void RTKBattlePassRewardButton_OnDrawBegin( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rui_behaviors/rtk_battlepass_reward_button.nut`

<a id="RTKBattlePassRewardButton_OnInitialize"></a>
### RTKBattlePassRewardButton_OnInitialize

```
void RTKBattlePassRewardButton_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rui_behaviors/rtk_battlepass_reward_button.nut`

<a id="RTKBattlePassRewardButton_Properties"></a>
### RTKBattlePassRewardButton_Properties

```
struct RTKBattlePassRewardButton_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/rui_behaviors/rtk_battlepass_reward_button.nut`

```
asset battlepassRewardRui
rtk_behavior button
int quantity = 0
int level = 0
bool isOwned = false
bool isTall = false
bool isRumble = false
bool isMastery = false
int flavGUID = 0
int rarityOrBadgeDisplayTier = 0
```

<a id="RTKBattlepassSummaryStruct"></a>
### RTKBattlepassSummaryStruct

```
struct RTKBattlepassSummaryStruct
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_controller.nut`

```
asset badgeAssetPath = $""
int currentLevel = 0
int displayLevel = 0
string description = ""
float progress = 0.0
string statusLabel = ""
string XPLabel = ""
asset levelStarAsset = $""
int levelStarSize = 24
bool enableBadges = false
bool enablePurchaseState = false
bool isSummaryClickable = false
asset bgAssetPath = $""
```

<a id="RTKBattlepassTrackItemStruct"></a>
### RTKBattlepassTrackItemStruct

```
struct RTKBattlepassTrackItemStruct
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_controller.nut`

```
int assetHeight = 124
int assetWidth = 104
asset badgeRuiAsset = $""
int badgeTier = -1
bool checked = false
asset decorationAssetPath = $""
string description = ""
asset eliteFrameAssetPath = $""
bool expanded = false
asset frameAssetPath = $""
int assetIconPositionY = 0
vector frameColor = <1.0, 1.0, 1.0>
float frameLightness = 0.0
float frameSaturation = 1.0
asset image = $""
int index = 0
bool isBadge = false
bool isChaseItem = false
bool isEliteItem = false
bool isPremiumItem = false
bool isFreeItem = false
bool showFreeIndicator = false
bool isFocused = false
int itemDisplayType = RTKPassTrackItemDisplayType.BATTLEPASS_ITEM_REGULAR
SettingsAssetGUID itemGUID
bool levelReached = false
int level = -1
bool locked = false
int quantity = 0
int quality = 0
int reverseIndex = 0
int spacing = 0
asset secondaryIconAsset = $""
int itemType = -1
```

<a id="RTKBattlepassTrackLevelStruct"></a>
### RTKBattlepassTrackLevelStruct

```
struct RTKBattlepassTrackLevelStruct
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_controller.nut`

```
int chaseItemCount
bool expanded
bool isBadge
bool isChaseItem
bool isCurrentLevel
bool isNextLevel
bool isOwned
bool pagesToRight
array< RTKBattlepassTrackItemStruct > items
int itemCount = 0
int level = 0
int width = 0
string levelText
float progress = 0.0
```

<a id="RTKBattlepassTrackSelectorPrizeStruct"></a>
### RTKBattlepassTrackSelectorPrizeStruct

```
struct RTKBattlepassTrackSelectorPrizeStruct
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_controller.nut`

```
asset assetPath = $""
int assetHeight = 132
int assetWidth = 178
bool useImageFit = true
string description = ""
bool exists = false
asset frameAssetPath = $""
vector assetIconPivot = <0.5, 0.5, 0>
vector frameColor = <1.0, 1.0, 1.0>
float frameLightness = 0.0
float frameSaturation = 1.0
bool isFocused = false
bool isFront = true
bool isSelected = false
bool isEliteItem = false
bool isPremiumItem = false
bool isFreeItem = false
bool showFreeIndicator = false
SettingsAssetGUID itemGUID
bool levelReached = false
bool locked = false
bool owned = false
float progress = 0
int quantity = 0
int quality = 0
asset secondaryIconAssetPath = $""
int itemType = -1
```

<a id="RTKBattlepassTrackSelectorStruct"></a>
### RTKBattlepassTrackSelectorStruct

```
struct RTKBattlepassTrackSelectorStruct
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_controller.nut`

```
int index = -1
int selectorType = 0
bool isSelected = false
bool exists = false
RTKBattlepassTrackSelectorPrizeStruct& frontPrize
RTKBattlepassTrackSelectorPrizeStruct& backPrize
bool canUseBackPrize = true
RTKBadgeModel& badge
```

<a id="RTKBonusMeterController_CheckBonusMeterIsCompleted"></a>
### RTKBonusMeterController_CheckBonusMeterIsCompleted

```
void RTKBonusMeterController_CheckBonusMeterIsCompleted(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/bonus_meter/rtk_bonus_meter_controller.nut`

<a id="RTKBonusMeterController_OnDestroy"></a>
### RTKBonusMeterController_OnDestroy

```
void RTKBonusMeterController_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/bonus_meter/rtk_bonus_meter_controller.nut`

<a id="RTKBonusMeterController_OnInitialize"></a>
### RTKBonusMeterController_OnInitialize

```
void RTKBonusMeterController_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/bonus_meter/rtk_bonus_meter_controller.nut`

<a id="RTKBonusMeterController_Properties"></a>
### RTKBonusMeterController_Properties

```
struct RTKBonusMeterController_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/bonus_meter/rtk_bonus_meter_controller.nut`

```
rtk_behavior animator
rtk_panel rewardsListPanel
rtk_behavior buttonBehavior
```

<a id="RTKBonusMeterController_SetPreviewMarkerVisibility"></a>
### RTKBonusMeterController_SetPreviewMarkerVisibility

```
void RTKBonusMeterController_SetPreviewMarkerVisibility( bool visible )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/bonus_meter/rtk_bonus_meter_controller.nut`

<a id="RTKBonusMeterController_SetPreviewQuantity"></a>
### RTKBonusMeterController_SetPreviewQuantity

```
void RTKBonusMeterController_SetPreviewQuantity( int packsToOpen )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/bonus_meter/rtk_bonus_meter_controller.nut`

<a id="RTKBonusMeterInfo"></a>
### RTKBonusMeterInfo

```
struct RTKBonusMeterInfo
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/bonus_meter/rtk_bonus_meter_controller.nut`

```
bool hasAllRewardsEarned
int currentMeterProgress
int endTime
int previewQuantityProgress
int previewProgress
int totalPacks
string rewardProgress
array<RTKBonusMeterRewardListItemInfo> rewardsList
asset rewardToEarnIconIconAsset = $""
int quality
bool showPreviewMarker
bool isActive
```

<a id="RTKBonusMeterRewardListItemInfo"></a>
### RTKBonusMeterRewardListItemInfo

```
struct RTKBonusMeterRewardListItemInfo
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/bonus_meter/rtk_bonus_meter_controller.nut`

```
string rewardName
string rewardCounter
int quality
bool isOwned
int state
```

<a id="RTKBoostStatusButton_OnDestroy"></a>
### RTKBoostStatusButton_OnDestroy

```
void RTKBoostStatusButton_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/progression_modifiers/buttons/rtk_progression_modifiers_boost_status_button.nut`

<a id="RTKBoostStatusButton_OnInitialize"></a>
### RTKBoostStatusButton_OnInitialize

```
void RTKBoostStatusButton_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/progression_modifiers/buttons/rtk_progression_modifiers_boost_status_button.nut`

<a id="RTKBoostStatusButton_Properties"></a>
### RTKBoostStatusButton_Properties

```
struct RTKBoostStatusButton_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/progression_modifiers/buttons/rtk_progression_modifiers_boost_status_button.nut`

```
rtk_behavior button
```

<a id="RTKBoostStatusButtonModel"></a>
### RTKBoostStatusButtonModel

```
struct RTKBoostStatusButtonModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/progression_modifiers/buttons/rtk_progression_modifiers_boost_status_button.nut`

```
bool isAcountXPAvailable
bool isBPStarsAvailable
bool isMasteryAvailable
```

<a id="RTKBreadcrumbHeader_GetTotalStepsNumber"></a>
### RTKBreadcrumbHeader_GetTotalStepsNumber

```
int RTKBreadcrumbHeader_GetTotalStepsNumber(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/components/rtk_breadcrumb_header.nut`

<a id="RTKBreadcrumbHeader_OnDestroy"></a>
### RTKBreadcrumbHeader_OnDestroy

```
void RTKBreadcrumbHeader_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/components/rtk_breadcrumb_header.nut`

<a id="RTKBreadcrumbHeader_OnInitialize"></a>
### RTKBreadcrumbHeader_OnInitialize

```
void RTKBreadcrumbHeader_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/components/rtk_breadcrumb_header.nut`

<a id="RTKBreadcrumbHeader_Properties"></a>
### RTKBreadcrumbHeader_Properties

```
struct RTKBreadcrumbHeader_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/components/rtk_breadcrumb_header.nut`

```
bool seasonalColors
rtk_panel leftImage
rtk_panel rightImage
```

<a id="RTKBreadcrumbHeader_PushStep"></a>
### RTKBreadcrumbHeader_PushStep

```
void RTKBreadcrumbHeader_PushStep( RTKBreadcrumbStepModel step )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/components/rtk_breadcrumb_header.nut`

<a id="RTKBreadcrumbHeader_RemoveAllSteps"></a>
### RTKBreadcrumbHeader_RemoveAllSteps

```
void RTKBreadcrumbHeader_RemoveAllSteps(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/components/rtk_breadcrumb_header.nut`

<a id="RTKBreadcrumbHeader_RemoveStep"></a>
### RTKBreadcrumbHeader_RemoveStep

```
void RTKBreadcrumbHeader_RemoveStep( int numSteps = 1 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/components/rtk_breadcrumb_header.nut`

<a id="RTKBreadcrumbHeaderModel"></a>
### RTKBreadcrumbHeaderModel

```
struct RTKBreadcrumbHeaderModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/components/rtk_breadcrumb_header.nut`

```
array<RTKBreadcrumbStepModel> breadcrumbSteps
```

<a id="RTKBreadcrumbStep_OnInitialize"></a>
### RTKBreadcrumbStep_OnInitialize

```
void RTKBreadcrumbStep_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/components/rtk_breadcrumb_header.nut`

<a id="RTKBreadcrumbStep_Properties"></a>
### RTKBreadcrumbStep_Properties

```
struct RTKBreadcrumbStep_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/components/rtk_breadcrumb_header.nut`

```
rtk_behavior buttonBehavior
int stepIndex
bool seasonalColors
rtk_behavior stepTitle
```

<a id="RTKBreadcrumbStepModel"></a>
### RTKBreadcrumbStepModel

```
struct RTKBreadcrumbStepModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/components/rtk_breadcrumb_header.nut`

```
rtk_behavior behaviorRef
int stepIndex
string title
bool isLastStep
```

<a id="RTKBrowseLootPoolInfo"></a>
### RTKBrowseLootPoolInfo

```
struct RTKBrowseLootPoolInfo
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/browse_loot_pool/rtk_browse_loot_pool_controller.nut`

```
string title
string subTitle
string eventCollectionAmmount
bool hasChasePreview
bool hasBundle
string footerText
bool isShowingBrowsable
array<RTKBrowseLootPoolItem> itemList
array<RTKBrowseLootPoolItem> packList
RTKIndividualItemInfo& individualItemInfo
RTKCollectionChaseItemInfo& chaseItemModel
```

<a id="RTKBrowseLootPoolItem"></a>
### RTKBrowseLootPoolItem

```
struct RTKBrowseLootPoolItem
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/browse_loot_pool/rtk_browse_loot_pool_controller.nut`

```
int guid
string name = ""
int quality = 0
int quantity = 1
bool quantityBackground = true
asset image = $""
asset nestedRuiAsset = $""
asset backgroundImage = $""
asset eventImage = $""
asset tagImage = $""
vector frameColor = <1.0, 1.0, 1.0>
vector backgroundColor = <1.0, 1.0, 1.0>
bool checked
bool locked
bool isFeaturedItem
bool isChaseItem
bool isBrowsable
bool isBackfill
bool hidePreview
string footerText
string browsingStepTitle
string browsingTitle
string browsingFooterText
RTKBrowseToolTipInfo& toolTipInfo
```

<a id="RTKBrowseLootPoolMenu_GetIndividualItemInfoStruct"></a>
### RTKBrowseLootPoolMenu_GetIndividualItemInfoStruct

```
RTKIndividualItemInfo RTKBrowseLootPoolMenu_GetIndividualItemInfoStruct( ItemFlavor itemFlavor )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/browse_loot_pool/rtk_browse_loot_pool_controller.nut`

<a id="RTKBrowseLootPoolMenu_GetItemInfoStruct"></a>
### RTKBrowseLootPoolMenu_GetItemInfoStruct

```
RTKBrowseLootPoolItem RTKBrowseLootPoolMenu_GetItemInfoStruct( UILootPoolItemData poolItem )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/browse_loot_pool/rtk_browse_loot_pool_controller.nut`

<a id="RTKBrowseLootPoolMenu_GetPackInfoStruct"></a>
### RTKBrowseLootPoolMenu_GetPackInfoStruct

```
RTKBrowseLootPoolItem RTKBrowseLootPoolMenu_GetPackInfoStruct( ItemFlavor itemFlavor )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/browse_loot_pool/rtk_browse_loot_pool_controller.nut`

<a id="RTKBrowseLootPoolMenu_OnDestroy"></a>
### RTKBrowseLootPoolMenu_OnDestroy

```
void RTKBrowseLootPoolMenu_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/browse_loot_pool/rtk_browse_loot_pool_controller.nut`

<a id="RTKBrowseLootPoolMenu_OnInitialize"></a>
### RTKBrowseLootPoolMenu_OnInitialize

```
void RTKBrowseLootPoolMenu_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/browse_loot_pool/rtk_browse_loot_pool_controller.nut`

<a id="RTKBrowseLootPoolMenu_Properties"></a>
### RTKBrowseLootPoolMenu_Properties

```
struct RTKBrowseLootPoolMenu_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/browse_loot_pool/rtk_browse_loot_pool_controller.nut`

```
rtk_behavior itemsListBinder
rtk_behavior packsListBinder
rtk_behavior gridScrollView
rtk_behavior chaseItemButton
rtk_behavior scrollContentArea
rtk_behavior scrollBarArea
```

<a id="RTKBrowseToolTipInfo"></a>
### RTKBrowseToolTipInfo

```
struct RTKBrowseToolTipInfo
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/browse_loot_pool/rtk_browse_loot_pool_controller.nut`

```
string title
string actionText
vector titleTextAltColor
vector actionTextAltColor
```

<a id="RTKCarousel_InitMetaData"></a>
### RTKCarousel_InitMetaData

```
void RTKCarousel_InitMetaData( string behaviorType, string structType )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_carousel.nut`

<a id="RTKCarousel_OnInitialize"></a>
### RTKCarousel_OnInitialize

```
void RTKCarousel_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_carousel.nut`

<a id="RTKCarousel_Properties"></a>
### RTKCarousel_Properties

```
struct RTKCarousel_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/rtk_carousel.nut`

```
rtk_behavior nextButton
rtk_behavior prevButton
rtk_behavior title
rtk_behavior animator
array<RTKCarouselPageEntry> pages
rtk_panel outPage
rtk_panel inPage
```

<a id="RTKCarouselPageEntry"></a>
### RTKCarouselPageEntry

```
struct RTKCarouselPageEntry
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/rtk_carousel.nut`

```
string titleText
rtk_panel page
```

<a id="RTKChallengeAltItemModel"></a>
### RTKChallengeAltItemModel

```
struct RTKChallengeAltItemModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_components.nut`

```
string description
int currentProgress = 0
int maxProgress = 0
```

<a id="RTKChallengeBlock_OnHoverEnter"></a>
### RTKChallengeBlock_OnHoverEnter

```
void RTKChallengeBlock_OnHoverEnter( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_components.nut`

<a id="RTKChallengeBlock_OnInitialize"></a>
### RTKChallengeBlock_OnInitialize

```
void RTKChallengeBlock_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_components.nut`

<a id="RTKChallengeBlock_OnPreDestroy"></a>
### RTKChallengeBlock_OnPreDestroy

```
void RTKChallengeBlock_OnPreDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_components.nut`

<a id="RTKChallengeBlock_Properties"></a>
### RTKChallengeBlock_Properties

```
struct RTKChallengeBlock_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_components.nut`

```
rtk_behavior buttonBehavior
string pathToPanelModel
int index
bool isCurrentChallengeBlock
void functionref() onClick
```

<a id="RTKChallengeBlock_RefreshHighlightStatus"></a>
### RTKChallengeBlock_RefreshHighlightStatus

```
void RTKChallengeBlock_RefreshHighlightStatus( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_components.nut`

<a id="RTKChallengeBlockModel"></a>
### RTKChallengeBlockModel

```
struct RTKChallengeBlockModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_components.nut`

```
int index
int blockType
bool isPinned = false
bool isTracked = false
bool isNewTag = true
bool isLocked
bool isCompleted
bool isShortBlock
string title
string rewards
int completedChallengeCount
string progressText
int endTime
int startTime
bool hasBoost = true
bool isBRMode = true
bool isNBRMode = true
bool hasNarratives
bool isMetaBlock
string pathToPanelModel
array<string> lockReason
array<bool> lockReasonAvailable
array<bool> lockReasonCompleted
```

<a id="RTKChallengeData"></a>
### RTKChallengeData

```
struct RTKChallengeData
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_simple_list_template_controller.nut`

```
int currentProgress
int maxProgress
string description
asset reward
int rewardQuantity
int tier
```

<a id="RTKChallengeGenericInspectPanel_OnBackPressed"></a>
### RTKChallengeGenericInspectPanel_OnBackPressed

```
void RTKChallengeGenericInspectPanel_OnBackPressed( var button )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_generic_inspect_controller.nut`

<a id="RTKChallengeItemEitherOrItemModel"></a>
### RTKChallengeItemEitherOrItemModel

```
struct RTKChallengeItemEitherOrItemModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_components.nut`

```
string altDescription = " "
int altCurrentProgress = 0
int altMaxProgress = 0
bool hasBoost = false
bool isBRMode = false
bool isNBRMode = false
```

<a id="RTKChallengeItemModel"></a>
### RTKChallengeItemModel

```
struct RTKChallengeItemModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_components.nut`

```
int challengeItemType = 0
string description
string title
string progressText
bool isTracked = false
int currentProgress = 0
int maxProgress = 0
bool hasBoost = false
bool isBRMode = false
bool isNBRMode = false
bool isCompleted
bool isInfinite
asset rewardIcon
int rewardQuantity = 0
string rewardString = " "
int mythicTier = -1
int currentTier
int maxTier
int rewardItemGUID
int challengeGUID
```

<a id="RTKChallengeItemNarrativeModel"></a>
### RTKChallengeItemNarrativeModel

```
struct RTKChallengeItemNarrativeModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_components.nut`

```
string altDescription
asset previewImage
```

<a id="RTKChallengeListItem_OnDestroy"></a>
### RTKChallengeListItem_OnDestroy

```
void RTKChallengeListItem_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_components.nut`

<a id="RTKChallengeListItem_OnHoverEnter"></a>
### RTKChallengeListItem_OnHoverEnter

```
void RTKChallengeListItem_OnHoverEnter( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_components.nut`

<a id="RTKChallengeListItem_OnInitialize"></a>
### RTKChallengeListItem_OnInitialize

```
void RTKChallengeListItem_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_components.nut`

<a id="RTKChallengeListItem_Properties"></a>
### RTKChallengeListItem_Properties

```
struct RTKChallengeListItem_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_components.nut`

```
rtk_behavior buttonBehavior
void functionref( rtk_behavior, int ) onClick
void functionref() onRewardInspected
void functionref() onHighlighted
```

<a id="RTKChallengeListTrayItem_OnInitialize"></a>
### RTKChallengeListTrayItem_OnInitialize

```
void RTKChallengeListTrayItem_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_components.nut`

<a id="RTKChallengeListTrayItem_Properties"></a>
### RTKChallengeListTrayItem_Properties

```
struct RTKChallengeListTrayItem_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_components.nut`

```
rtk_behavior buttonBehavior
void functionref( rtk_behavior, int ) onClick
void functionref() onRewardInspected
void functionref() onHighlighted
```

<a id="RTKChallengeModeTagModel"></a>
### RTKChallengeModeTagModel

```
struct RTKChallengeModeTagModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_components.nut`

```
vector tagColor
string tagString
```

<a id="RTKChallengeRerollButton_OnInitialize"></a>
### RTKChallengeRerollButton_OnInitialize

```
void RTKChallengeRerollButton_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_components.nut`

<a id="RTKChallengeRerollButton_Properties"></a>
### RTKChallengeRerollButton_Properties

```
struct RTKChallengeRerollButton_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_components.nut`

```
rtk_behavior buttonBehavior
```

<a id="RTKChallenges_GetBlockChallengeModeTagData"></a>
### RTKChallenges_GetBlockChallengeModeTagData

```
array<RTKChallengeModeTagModel> RTKChallenges_GetBlockChallengeModeTagData( ChallengeBlock block )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_components.nut`

<a id="RTKChallenges_GetChallengeDataModelStructName"></a>
### RTKChallenges_GetChallengeDataModelStructName

```
string RTKChallenges_GetChallengeDataModelStructName( int challengeListType )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_components.nut`

<a id="RTKChallenges_GetChallengeListItemButtonDisplayType"></a>
### RTKChallenges_GetChallengeListItemButtonDisplayType

```
int RTKChallenges_GetChallengeListItemButtonDisplayType( ItemFlavor challenge )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_components.nut`

<a id="RTKChallenges_GetChallengeModeTagData"></a>
### RTKChallenges_GetChallengeModeTagData

```
RTKChallengeModeTagModel RTKChallenges_GetChallengeModeTagData( ItemFlavor challenge, bool getAlt = false )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_components.nut`

<a id="RTKChallenges_GetTileChallengeModeTagData"></a>
### RTKChallenges_GetTileChallengeModeTagData

```
array<RTKChallengeModeTagModel> RTKChallenges_GetTileChallengeModeTagData( ChallengeTile tile )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_components.nut`

<a id="RTKChallenges_IsItemFlavForPreview"></a>
### RTKChallenges_IsItemFlavForPreview

```
bool RTKChallenges_IsItemFlavForPreview( ItemFlavor item )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_components.nut`

<a id="RTKChallengesGenericInspectPanel_OnDestroy"></a>
### RTKChallengesGenericInspectPanel_OnDestroy

```
void RTKChallengesGenericInspectPanel_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_generic_inspect_controller.nut`

<a id="RTKChallengesGenericInspectPanel_OnInitialize"></a>
### RTKChallengesGenericInspectPanel_OnInitialize

```
void RTKChallengesGenericInspectPanel_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_generic_inspect_controller.nut`

<a id="RTKChallengesGenericInspectPanel_Properties"></a>
### RTKChallengesGenericInspectPanel_Properties

```
struct RTKChallengesGenericInspectPanel_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_generic_inspect_controller.nut`

```
rtk_behavior slidingListInspectBehavior
rtk_panel blocksParent
rtk_behavior itemListPrefabInstantiator
rtk_panel paginationNav
rtk_behavior deeplinkButton
rtk_behavior blocksScrollView
```

<a id="RTKChallengesGenericInspectPanelModel"></a>
### RTKChallengesGenericInspectPanelModel

```
struct RTKChallengesGenericInspectPanelModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_generic_inspect_controller.nut`

```
string title
int endTime
int displayType
int challengeBlockIndex
string linkType
string link
string deeplinkLabel
asset deeplinkIcon
string timerDisplayString
string currentBlockProgress
bool showTimer
array<RTKChallengesPaginationPip> navPipArray
```

<a id="RTKChallengesKeyArtInspectPanel_OnInitialize"></a>
### RTKChallengesKeyArtInspectPanel_OnInitialize

```
void RTKChallengesKeyArtInspectPanel_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_key_art_inspect_controller.nut`

<a id="RTKChallengesKeyArtInspectPanel_Properties"></a>
### RTKChallengesKeyArtInspectPanel_Properties

```
struct RTKChallengesKeyArtInspectPanel_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_key_art_inspect_controller.nut`

<a id="RTKChallengesKeyArtInspectPanelModel"></a>
### RTKChallengesKeyArtInspectPanelModel

```
struct RTKChallengesKeyArtInspectPanelModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_key_art_inspect_controller.nut`

```
string title
```

<a id="RTKChallengesPaginationPip"></a>
### RTKChallengesPaginationPip

```
struct RTKChallengesPaginationPip
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_generic_inspect_controller.nut`

```
bool isActive
bool isCompleted
bool isLocked
```

<a id="RTKChallengesPanel_BuildBaseChallengeListItemInfo"></a>
### RTKChallengesPanel_BuildBaseChallengeListItemInfo

```
void RTKChallengesPanel_BuildBaseChallengeListItemInfo( rtk_struct challengeStruct, ItemFlavor challenge, ChallengeBlock block )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_generic_inspect_controller.nut`

<a id="RTKChallengesPanel_BuildBaseDataModel"></a>
### RTKChallengesPanel_BuildBaseDataModel

```
void RTKChallengesPanel_BuildBaseDataModel( rtk_struct panelStruct, string pathToPanelModel )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_generic_inspect_controller.nut`

<a id="RTKChallengesPanel_BuildIndividualChallengeListItemInfo"></a>
### RTKChallengesPanel_BuildIndividualChallengeListItemInfo

```
void RTKChallengesPanel_BuildIndividualChallengeListItemInfo( rtk_struct challengeStruct, ItemFlavor challenge )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_generic_inspect_controller.nut`

<a id="RTKChallengesPanel_GetTimerDisplayString"></a>
### RTKChallengesPanel_GetTimerDisplayString

```
string RTKChallengesPanel_GetTimerDisplayString( ChallengeTile tile )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_generic_inspect_controller.nut`

<a id="RTKChallengesPanel_GetTimerDisplayTimestamp"></a>
### RTKChallengesPanel_GetTimerDisplayTimestamp

```
int RTKChallengesPanel_GetTimerDisplayTimestamp( ChallengeTile tile )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_generic_inspect_controller.nut`

<a id="RTKChallengesPanel_OnInitialize"></a>
### RTKChallengesPanel_OnInitialize

```
void RTKChallengesPanel_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_screen_controller.nut`

<a id="RTKChallengesPanel_Properties"></a>
### RTKChallengesPanel_Properties

```
struct RTKChallengesPanel_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_screen_controller.nut`

```
rtk_behavior tilesBinder
```

<a id="RTKChallengesPanelModel"></a>
### RTKChallengesPanelModel

```
struct RTKChallengesPanelModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_screen_controller.nut`

```
string title
```

<a id="RTKChallengesSimpleListTemplate_OnDestroy"></a>
### RTKChallengesSimpleListTemplate_OnDestroy

```
void RTKChallengesSimpleListTemplate_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_simple_list_template_controller.nut`

<a id="RTKChallengesSimpleListTemplate_OnInitialize"></a>
### RTKChallengesSimpleListTemplate_OnInitialize

```
void RTKChallengesSimpleListTemplate_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_simple_list_template_controller.nut`

<a id="RTKChallengesSimpleListTemplate_Properties"></a>
### RTKChallengesSimpleListTemplate_Properties

```
struct RTKChallengesSimpleListTemplate_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_simple_list_template_controller.nut`

```
rtk_panel itemsParentPanel
string genericPanelFullPath
int challengeBlockIndex
```

<a id="RTKChallengesSimpleListTemplateModel"></a>
### RTKChallengesSimpleListTemplateModel

```
struct RTKChallengesSimpleListTemplateModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_simple_list_template_controller.nut`

```
string title
string subtitle
string pathToModel
string pathToChallenges
```

<a id="RTKChallengeTileModel"></a>
### RTKChallengeTileModel

```
struct RTKChallengeTileModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_components.nut`

```
string title
int endTime
int category
int progressionDisplayType
string timerFormat
asset customTimerIconAssetPath
string highlightReward
asset backgroundImage
bool isPinned
bool isTracked
bool isNewTag
bool hasBoost
bool isBRMode
bool isNBRMode
bool hasNarratives
bool isCompleted
```

<a id="RTKChallengeTileType1Info"></a>
### RTKChallengeTileType1Info

```
struct RTKChallengeTileType1Info
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_screen_controller.nut`

```
int currentProgress
int maxProgress
string format
```

<a id="RTKChallengeTileType2Info"></a>
### RTKChallengeTileType2Info

```
struct RTKChallengeTileType2Info
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_screen_controller.nut`

```
array<bool> challengeCompletion
string title
```

<a id="RTKCharacterSelect_OnInitialize"></a>
### RTKCharacterSelect_OnInitialize

```
void RTKCharacterSelect_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/gameplay_flow/rtk_character_select.nut`

<a id="RTKCharacterSelect_Properties"></a>
### RTKCharacterSelect_Properties

```
struct RTKCharacterSelect_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/gameplay_flow/rtk_character_select.nut`

```
rtk_behavior tabbedPaginationBehavior
```

<a id="RTKCharacterSkillInfoItemModel"></a>
### RTKCharacterSkillInfoItemModel

```
struct RTKCharacterSkillInfoItemModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/legend_upgrades/rtk_lobby_legends_menu_controller.nut`

```
asset icon
string headerText
string descText
string headerTooltip
string descTooltip
```

<a id="RTKCharacterSkillsInfo_OnDestroy"></a>
### RTKCharacterSkillsInfo_OnDestroy

```
void RTKCharacterSkillsInfo_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/legend_upgrades/rtk_lobby_legends_menu_controller.nut`

<a id="RTKCharacterSkillsInfo_OnInitialize"></a>
### RTKCharacterSkillsInfo_OnInitialize

```
void RTKCharacterSkillsInfo_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/legend_upgrades/rtk_lobby_legends_menu_controller.nut`

<a id="RTKCharacterSkillsInfo_Properties"></a>
### RTKCharacterSkillsInfo_Properties

```
struct RTKCharacterSkillsInfo_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/legend_upgrades/rtk_lobby_legends_menu_controller.nut`

```
string characterGUID
```

<a id="RTKCharacterSkillsInfoModel"></a>
### RTKCharacterSkillsInfoModel

```
struct RTKCharacterSkillsInfoModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/legend_upgrades/rtk_lobby_legends_menu_controller.nut`

```
string mainText
string subText
array<RTKCharacterSkillInfoItemModel> characterSkillItems
RTKCharacterSkillInfoItemModel& characterClassInfo
array<RTKCharacterSkillInfoItemModel> characterClassItems
```

<a id="RTKCharacterSkillsModel_GetModelFromItemFlav"></a>
### RTKCharacterSkillsModel_GetModelFromItemFlav

```
RTKCharacterSkillsInfoModel RTKCharacterSkillsModel_GetModelFromItemFlav( ItemFlavor character )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/legend_upgrades/rtk_lobby_legends_menu_controller.nut`

<a id="RTKCharacterSkillsModel_SetCharacter"></a>
### RTKCharacterSkillsModel_SetCharacter

```
void RTKCharacterSkillsModel_SetCharacter( ItemFlavor character )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/legend_upgrades/rtk_lobby_legends_menu_controller.nut`

<a id="RTKCharacterSkinInfoModel"></a>
### RTKCharacterSkinInfoModel

```
struct RTKCharacterSkinInfoModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/legend_upgrades/rtk_lobby_legends_menu_controller.nut`

```
string skinText
int skinQuality
```

<a id="RTKCharacterSkinInfoModel_SetPickingPlayerSkinInfo"></a>
### RTKCharacterSkinInfoModel_SetPickingPlayerSkinInfo

```
void RTKCharacterSkinInfoModel_SetPickingPlayerSkinInfo( ItemFlavor characterSkin )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/legend_upgrades/rtk_lobby_legends_menu_controller.nut`

<a id="RTKCollapsableShell_AddOnCategoryButtonListener"></a>
### RTKCollapsableShell_AddOnCategoryButtonListener

```
int RTKCollapsableShell_AddOnCategoryButtonListener( rtk_behavior self, void functionref( rtk_panel, bool ) handler )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_collapsable_shell.nut`

<a id="RTKCollapsableShell_OnInitialize"></a>
### RTKCollapsableShell_OnInitialize

```
void RTKCollapsableShell_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_collapsable_shell.nut`

<a id="RTKCollapsableShell_Properties"></a>
### RTKCollapsableShell_Properties

```
struct RTKCollapsableShell_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/rtk_collapsable_shell.nut`

```
rtk_panel categoryPanel
rtk_panel contentPanel
void functionref( rtk_panel collapsableShellContentPanel, bool isOpen ) onCategoryButtonPressed = null
```

<a id="RTKCollectionChaseItemInfo"></a>
### RTKCollectionChaseItemInfo

```
struct RTKCollectionChaseItemInfo
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/events/collection/rtk_collection_event_controller.nut`

```
bool visible = false
int quality
int state
bool isOwned
bool isPrestigeSkin
asset icon
int totalItems
int currentCollectedItems
string chaseItemTitleFormat
array< string > chaseItemTitleArgs
string chaseItemSubtitle
string chaseItemDescription
RTKCollectionCollectedItemInfoTooltip& tooltipInfo
SettingsAssetGUID calEventCollection
array< RTKCollectionMythicTierPipsInfo > pips
```

<a id="RTKCollectionCollectedItemInfo"></a>
### RTKCollectionCollectedItemInfo

```
struct RTKCollectionCollectedItemInfo
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/events/collection/rtk_collection_event_controller.nut`

```
bool visible = false
int quality
int state
bool isOwned
bool isPurchasable
bool isRestricted
asset icon
int price
int index
RTKCollectionCollectedItemInfoTooltip& tooltipInfo
```

<a id="RTKCollectionCollectedItemInfoTooltip"></a>
### RTKCollectionCollectedItemInfoTooltip

```
struct RTKCollectionCollectedItemInfoTooltip
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/events/collection/rtk_collection_event_controller.nut`

```
string titleText
```

<a id="RTKCollectionDetailsPanelInfo"></a>
### RTKCollectionDetailsPanelInfo

```
struct RTKCollectionDetailsPanelInfo
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/events/collection/rtk_collection_event_controller.nut`

```
string name
int quality
bool isOwned
bool isRestricted
asset packIcon
asset coinIcon1
asset coinIcon2
string preTitle
string title
string subTitle
string packName
int price1
int price2
array<float> progress
bool packDetailsVisible
bool unlockWithDetailsVisible
bool prestigeSkinDetailsVisible
bool heirloomDetailsVisible
bool artifactDetailsVisible
string mythicTitle
array< RTKCollectionMythicTierInfo > mythicTiers
```

<a id="RTKCollectionEventPanel_InitMetaData"></a>
### RTKCollectionEventPanel_InitMetaData

```
void RTKCollectionEventPanel_InitMetaData( string behaviorType, string structType )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/collection/rtk_collection_event_controller.nut`

<a id="RTKCollectionEventPanel_ModelStruct"></a>
### RTKCollectionEventPanel_ModelStruct

```
struct RTKCollectionEventPanel_ModelStruct
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/events/collection/rtk_collection_event_controller.nut`

```
bool visible = false
string name
string currentPageTitle
string eventTitleText
string titleCounterLocalizationString
int titleEndTimestamp
int totalItems
int currentCollectedItems
bool isRestricted
SettingsAssetGUID calEventCollection
RTKCollectionChaseItemInfo& chaseItemModel
RTKCollectionPackInfo& packModel
array< RTKCollectionCollectedItemInfo > collectedItemsModel
RTKCollectionDetailsPanelInfo& detailsInfo
RTKCollectionGiftButtonData& giftButtonData
RTKCollectionPurchaseButtonData& purchaseButtonData
```

<a id="RTKCollectionEventPanel_OnDestroy"></a>
### RTKCollectionEventPanel_OnDestroy

```
void RTKCollectionEventPanel_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/collection/rtk_collection_event_controller.nut`

<a id="RTKCollectionEventPanel_OnInitialize"></a>
### RTKCollectionEventPanel_OnInitialize

```
void RTKCollectionEventPanel_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/collection/rtk_collection_event_controller.nut`

<a id="RTKCollectionEventPanel_Properties"></a>
### RTKCollectionEventPanel_Properties

```
struct RTKCollectionEventPanel_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/events/collection/rtk_collection_event_controller.nut`

```
rtk_behavior giftButton
rtk_behavior purchaseButton
rtk_panel offersGrid
rtk_behavior eventPackOpenerHolder
rtk_behavior openPackButton
rtk_behavior chaseButton
rtk_behavior informationButton
rtk_panel mythicTierBreakdown
rtk_panel heirloomBreakdown
```

<a id="RTKCollectionEventPanel_UpdateChaseItem"></a>
### RTKCollectionEventPanel_UpdateChaseItem

```
void RTKCollectionEventPanel_UpdateChaseItem(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/collection/rtk_collection_event_controller.nut`

<a id="RTKCollectionGiftButtonData"></a>
### RTKCollectionGiftButtonData

```
struct RTKCollectionGiftButtonData
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/events/collection/rtk_collection_event_controller.nut`

```
bool visible
int state
```

<a id="RTKCollectionMythicTierInfo"></a>
### RTKCollectionMythicTierInfo

```
struct RTKCollectionMythicTierInfo
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/events/collection/rtk_collection_event_controller.nut`

```
asset image
string tooltipTitle
int imageSize
bool locked
bool showLink
bool showArrow
array< RTKCollectionMythicTierPipsInfo > pips
```

<a id="RTKCollectionMythicTierPipsInfo"></a>
### RTKCollectionMythicTierPipsInfo

```
struct RTKCollectionMythicTierPipsInfo
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/events/collection/rtk_collection_event_controller.nut`

```
vector color
```

<a id="RTKCollectionPackInfo"></a>
### RTKCollectionPackInfo

```
struct RTKCollectionPackInfo
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/events/collection/rtk_collection_event_controller.nut`

```
string packCountText
string packTitleText
string packDescriptionText
asset icon
int state
```

<a id="RTKCollectionPurchaseButtonData"></a>
### RTKCollectionPurchaseButtonData

```
struct RTKCollectionPurchaseButtonData
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/events/collection/rtk_collection_event_controller.nut`

```
bool visible
bool interactive
int price
string title
string details
bool detailsVisible
```

<a id="RTKColorblindSettings_OnInitialize"></a>
### RTKColorblindSettings_OnInitialize

```
void RTKColorblindSettings_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/settings/rtk_colorblind_settings.nut`

<a id="RTKColorblindSettings_Properties"></a>
### RTKColorblindSettings_Properties

```
struct RTKColorblindSettings_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/settings/rtk_colorblind_settings.nut`

```
asset previewAsset
rtk_behavior dropdown
rtk_behavior outputLabel
```

<a id="RTKColorPaletteDevMenu_OnDestroy"></a>
### RTKColorPaletteDevMenu_OnDestroy

```
void RTKColorPaletteDevMenu_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/dev/rtk_color_palette_dev_menu.nut`

<a id="RTKColorPaletteDevMenu_OnInitialize"></a>
### RTKColorPaletteDevMenu_OnInitialize

```
void RTKColorPaletteDevMenu_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/dev/rtk_color_palette_dev_menu.nut`

<a id="RTKColorPaletteDevMenu_Properties"></a>
### RTKColorPaletteDevMenu_Properties

```
struct RTKColorPaletteDevMenu_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/dev/rtk_color_palette_dev_menu.nut`

```
rtk_panel colors
rtk_panel defaultColorButton
rtk_panel protanopiaColorButton
rtk_panel deuteranopiaColorButton
rtk_panel tritanopiaColorButton
```

<a id="RTKColorPaletteEntity"></a>
### RTKColorPaletteEntity

```
struct RTKColorPaletteEntity
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/dev/rtk_color_palette_dev_menu.nut`

```
string name
vector mainColor
vector protanopiaColor
vector deuteranopiaColor
vector tritanopiaColor
```

<a id="RTKColorPaletteModel"></a>
### RTKColorPaletteModel

```
struct RTKColorPaletteModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/dev/rtk_color_palette_dev_menu.nut`

```
array<RTKColorPaletteEntity> colorPaletteTable
int selectedIndex
RTKColorPaletteEntity& selectedColor
vector selectedColorType
```

<a id="RTKCore_RegisterSignals"></a>
### RTKCore_RegisterSignals

```
void RTKCore_RegisterSignals(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/_rtk_core.nut`

<a id="RTKCosmeticEquip_AlphabeticalSortFunc"></a>
### RTKCosmeticEquip_AlphabeticalSortFunc

```
int RTKCosmeticEquip_AlphabeticalSortFunc( ItemFlavor a, ItemFlavor b, LoadoutEntry loadoutEntry, int functionref( ItemFlavor ) getSortOrdinalFunc = null )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquip_DefaultSortFunc"></a>
### RTKCosmeticEquip_DefaultSortFunc

```
int RTKCosmeticEquip_DefaultSortFunc( ItemFlavor a, ItemFlavor b, LoadoutEntry loadoutEntry, int functionref( ItemFlavor ) getSortOrdinalFunc = null )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquip_DoesItemNeedCharacterUnlockedFirst"></a>
### RTKCosmeticEquip_DoesItemNeedCharacterUnlockedFirst

```
bool RTKCosmeticEquip_DoesItemNeedCharacterUnlockedFirst( ItemFlavor itemFlav )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquip_GetCurrentItemModel"></a>
### RTKCosmeticEquip_GetCurrentItemModel

```
RTKCosmeticListItemModel ornull RTKCosmeticEquip_GetCurrentItemModel( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquip_GetDeEquipItemState"></a>
### RTKCosmeticEquip_GetDeEquipItemState

```
int RTKCosmeticEquip_GetDeEquipItemState( int previousState )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquip_GetDefaultSortFuncNames"></a>
### RTKCosmeticEquip_GetDefaultSortFuncNames

```
array<string> RTKCosmeticEquip_GetDefaultSortFuncNames(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquip_GetDeSelectItemState"></a>
### RTKCosmeticEquip_GetDeSelectItemState

```
int RTKCosmeticEquip_GetDeSelectItemState( int previousState )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquip_GetEquipItemState"></a>
### RTKCosmeticEquip_GetEquipItemState

```
int RTKCosmeticEquip_GetEquipItemState( int previousState )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquip_GetItemModelByFlavGUID"></a>
### RTKCosmeticEquip_GetItemModelByFlavGUID

```
RTKCosmeticListItemModel ornull RTKCosmeticEquip_GetItemModelByFlavGUID( rtk_behavior self, int flavGUID )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquip_GetSelectItemState"></a>
### RTKCosmeticEquip_GetSelectItemState

```
int RTKCosmeticEquip_GetSelectItemState( int previousState )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquip_IsItemUnlockable"></a>
### RTKCosmeticEquip_IsItemUnlockable

```
bool RTKCosmeticEquip_IsItemUnlockable( int flavGUID )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquip_IsLockedAndHidden"></a>
### RTKCosmeticEquip_IsLockedAndHidden

```
bool RTKCosmeticEquip_IsLockedAndHidden( ItemFlavor item, array<LoadoutEntry> loadoutEntries )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquip_RaritySortFunc"></a>
### RTKCosmeticEquip_RaritySortFunc

```
int RTKCosmeticEquip_RaritySortFunc( ItemFlavor a, ItemFlavor b, LoadoutEntry loadoutEntry, int functionref( ItemFlavor ) getSortOrdinalFunc = null )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquip_UnownedSortFunc"></a>
### RTKCosmeticEquip_UnownedSortFunc

```
int RTKCosmeticEquip_UnownedSortFunc( ItemFlavor a, ItemFlavor b, LoadoutEntry loadoutEntry, int functionref( ItemFlavor ) getSortOrdinalFunc = null )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquipScreen_AddBackFooterOptions"></a>
### RTKCosmeticEquipScreen_AddBackFooterOptions

```
void RTKCosmeticEquipScreen_AddBackFooterOptions( rtk_behavior self, var panel )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquipScreen_AddFavoriteFooterOptions"></a>
### RTKCosmeticEquipScreen_AddFavoriteFooterOptions

```
void RTKCosmeticEquipScreen_AddFavoriteFooterOptions( rtk_behavior self, var panel, bool functionref() isItemFavoritableOrrideFunc = null, bool functionref() isItemFavoriteOverrideFunc = null )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquipScreen_AddSelectEquipFooterOptions"></a>
### RTKCosmeticEquipScreen_AddSelectEquipFooterOptions

```
void RTKCosmeticEquipScreen_AddSelectEquipFooterOptions( rtk_behavior self, var panel, bool functionref() isItemFocusedOverrideFunc = null, bool functionref() isItemEquippableOverrideFunc = null )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquipScreen_AddShowHideUIToggleFooterOption"></a>
### RTKCosmeticEquipScreen_AddShowHideUIToggleFooterOption

```
void RTKCosmeticEquipScreen_AddShowHideUIToggleFooterOption( rtk_behavior self, var panel )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquipScreen_AddSortFooterOption"></a>
### RTKCosmeticEquipScreen_AddSortFooterOption

```
void RTKCosmeticEquipScreen_AddSortFooterOption( rtk_behavior self, var panel )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquipScreen_AddUnlockFooterOptions"></a>
### RTKCosmeticEquipScreen_AddUnlockFooterOptions

```
void RTKCosmeticEquipScreen_AddUnlockFooterOptions( rtk_behavior self, var panel, bool functionref() isItemLockedOverrideFunc = null )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquipScreen_AddZoomFooterOption"></a>
### RTKCosmeticEquipScreen_AddZoomFooterOption

```
void RTKCosmeticEquipScreen_AddZoomFooterOption( rtk_behavior self, var panel )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquipScreen_AutoSubscribeOnItemEquip"></a>
### RTKCosmeticEquipScreen_AutoSubscribeOnItemEquip

```
void RTKCosmeticEquipScreen_AutoSubscribeOnItemEquip( rtk_behavior self, void functionref( int ) handler )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquipScreen_AutoSubscribeOnItemFavorite"></a>
### RTKCosmeticEquipScreen_AutoSubscribeOnItemFavorite

```
void RTKCosmeticEquipScreen_AutoSubscribeOnItemFavorite( rtk_behavior self, void functionref( int ) handler )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquipScreen_AutoSubscribeOnItemHighlight"></a>
### RTKCosmeticEquipScreen_AutoSubscribeOnItemHighlight

```
void RTKCosmeticEquipScreen_AutoSubscribeOnItemHighlight( rtk_behavior self, void functionref( int ) handler )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquipScreen_AutoSubscribeOnItemPreview"></a>
### RTKCosmeticEquipScreen_AutoSubscribeOnItemPreview

```
void RTKCosmeticEquipScreen_AutoSubscribeOnItemPreview( rtk_behavior self, void functionref( int ) handler )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquipScreen_AutoSubscribeOnItemTryUnlock"></a>
### RTKCosmeticEquipScreen_AutoSubscribeOnItemTryUnlock

```
void RTKCosmeticEquipScreen_AutoSubscribeOnItemTryUnlock( rtk_behavior self, void functionref( int ) handler )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquipScreen_CycleSortFunc"></a>
### RTKCosmeticEquipScreen_CycleSortFunc

```
void RTKCosmeticEquipScreen_CycleSortFunc( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquipScreen_GenericInitItemList"></a>
### RTKCosmeticEquipScreen_GenericInitItemList

```
void RTKCosmeticEquipScreen_GenericInitItemList( rtk_behavior self, CosmeticEquipScreenInitSettings initSettings )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquipScreen_GenericIsItemEquippable"></a>
### RTKCosmeticEquipScreen_GenericIsItemEquippable

```
bool RTKCosmeticEquipScreen_GenericIsItemEquippable( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquipScreen_GenericIsItemFavoritable"></a>
### RTKCosmeticEquipScreen_GenericIsItemFavoritable

```
bool RTKCosmeticEquipScreen_GenericIsItemFavoritable( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquipScreen_GenericIsItemFavorite"></a>
### RTKCosmeticEquipScreen_GenericIsItemFavorite

```
bool RTKCosmeticEquipScreen_GenericIsItemFavorite( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquipScreen_GenericIsItemFocused"></a>
### RTKCosmeticEquipScreen_GenericIsItemFocused

```
bool RTKCosmeticEquipScreen_GenericIsItemFocused( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquipScreen_GenericIsItemUnlockable"></a>
### RTKCosmeticEquipScreen_GenericIsItemUnlockable

```
bool RTKCosmeticEquipScreen_GenericIsItemUnlockable( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquipScreen_GenericOnItemEquip"></a>
### RTKCosmeticEquipScreen_GenericOnItemEquip

```
void RTKCosmeticEquipScreen_GenericOnItemEquip( rtk_behavior self, int flavGUID )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquipScreen_GenericOnItemFavorite"></a>
### RTKCosmeticEquipScreen_GenericOnItemFavorite

```
void RTKCosmeticEquipScreen_GenericOnItemFavorite( rtk_behavior self, int flavGUID )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquipScreen_GenericOnItemHighlight"></a>
### RTKCosmeticEquipScreen_GenericOnItemHighlight

```
void RTKCosmeticEquipScreen_GenericOnItemHighlight( rtk_behavior self, int flavGUID )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquipScreen_GenericOnItemPreview"></a>
### RTKCosmeticEquipScreen_GenericOnItemPreview

```
void RTKCosmeticEquipScreen_GenericOnItemPreview( rtk_behavior self, int flavGUID )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquipScreen_GenericOnItemTryUnlock"></a>
### RTKCosmeticEquipScreen_GenericOnItemTryUnlock

```
void RTKCosmeticEquipScreen_GenericOnItemTryUnlock( rtk_behavior self, int flavGUID )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquipScreen_GenericRefreshItemList"></a>
### RTKCosmeticEquipScreen_GenericRefreshItemList

```
void RTKCosmeticEquipScreen_GenericRefreshItemList( rtk_behavior self, bool resetPreviewItem = false )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquipScreen_GetEquipGUID"></a>
### RTKCosmeticEquipScreen_GetEquipGUID

```
int RTKCosmeticEquipScreen_GetEquipGUID( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquipScreen_GetItemListModel"></a>
### RTKCosmeticEquipScreen_GetItemListModel

```
array<RTKCosmeticListItemModel> RTKCosmeticEquipScreen_GetItemListModel( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquipScreen_GetPreviewGUID"></a>
### RTKCosmeticEquipScreen_GetPreviewGUID

```
int RTKCosmeticEquipScreen_GetPreviewGUID( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquipScreen_OnDestroy"></a>
### RTKCosmeticEquipScreen_OnDestroy

```
void RTKCosmeticEquipScreen_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquipScreen_OnInitialize"></a>
### RTKCosmeticEquipScreen_OnInitialize

```
void RTKCosmeticEquipScreen_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquipScreen_OverrideGRXCallbacks"></a>
### RTKCosmeticEquipScreen_OverrideGRXCallbacks

```
void RTKCosmeticEquipScreen_OverrideGRXCallbacks( rtk_behavior self, void functionref() handler = null )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquipScreen_OverridePrimaryButtonFunction"></a>
### RTKCosmeticEquipScreen_OverridePrimaryButtonFunction

```
void RTKCosmeticEquipScreen_OverridePrimaryButtonFunction( rtk_behavior self, void functionref( rtk_behavior, int, int ) handler )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquipScreen_OverrideSecondaryButtonFunction"></a>
### RTKCosmeticEquipScreen_OverrideSecondaryButtonFunction

```
void RTKCosmeticEquipScreen_OverrideSecondaryButtonFunction( rtk_behavior self, void functionref( rtk_behavior, int, int ) handler )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquipScreen_Properties"></a>
### RTKCosmeticEquipScreen_Properties

```
struct RTKCosmeticEquipScreen_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

```
rtk_behavior primaryButton
rtk_behavior secondaryButton
rtk_behavior tertiaryButton
rtk_behavior animatorBehavior
string modelPath
bool enableSecondaryButton
int currentPreviewGUID
void functionref( int ) onCosmeticPreview
void functionref( int ) onCosmeticEquip
void functionref( int ) onCosmeticHighlight
void functionref( int ) onCosmeticFavorite
void functionref( int ) onCosmeticTryUnlock
```

<a id="RTKCosmeticEquipScreen_SetAutoSubscribeCallbacks"></a>
### RTKCosmeticEquipScreen_SetAutoSubscribeCallbacks

```
void RTKCosmeticEquipScreen_SetAutoSubscribeCallbacks( rtk_behavior self, void functionref( int ) previewHandler = null, void functionref( int ) equipHandler = null, void functionref( int ) highlightHandler = null, void functionref( int ) favoriteHandler = null, void functionref( int ) tryUnlockHandler = null )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquipScreen_SetCurrentEquipGUID"></a>
### RTKCosmeticEquipScreen_SetCurrentEquipGUID

```
void RTKCosmeticEquipScreen_SetCurrentEquipGUID( rtk_behavior self, int equipGUID )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquipScreen_SetCurrentPreviewGUID"></a>
### RTKCosmeticEquipScreen_SetCurrentPreviewGUID

```
void RTKCosmeticEquipScreen_SetCurrentPreviewGUID( rtk_behavior self, int previewGUID )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquipScreen_SetDescText"></a>
### RTKCosmeticEquipScreen_SetDescText

```
void RTKCosmeticEquipScreen_SetDescText( rtk_behavior self, string descText )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquipScreen_SetItemListModel"></a>
### RTKCosmeticEquipScreen_SetItemListModel

```
void RTKCosmeticEquipScreen_SetItemListModel( rtk_behavior self, array<RTKCosmeticListItemModel> cosmeticList )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquipScreen_SetItemsOwnedText"></a>
### RTKCosmeticEquipScreen_SetItemsOwnedText

```
void RTKCosmeticEquipScreen_SetItemsOwnedText( rtk_behavior self, string descText )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquipScreen_SetPrimaryButtonVisible"></a>
### RTKCosmeticEquipScreen_SetPrimaryButtonVisible

```
void RTKCosmeticEquipScreen_SetPrimaryButtonVisible( rtk_behavior self, bool buttonVisible )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquipScreen_SetSecondaryButtonVisible"></a>
### RTKCosmeticEquipScreen_SetSecondaryButtonVisible

```
void RTKCosmeticEquipScreen_SetSecondaryButtonVisible( rtk_behavior self, bool buttonVisible, string secondaryButtonText = " " )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquipScreen_SetTertiaryButtonVisible"></a>
### RTKCosmeticEquipScreen_SetTertiaryButtonVisible

```
void RTKCosmeticEquipScreen_SetTertiaryButtonVisible( rtk_behavior self, bool buttonVisible )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquipScreen_ShowCharacterGarmentPreview"></a>
### RTKCosmeticEquipScreen_ShowCharacterGarmentPreview

```
void RTKCosmeticEquipScreen_ShowCharacterGarmentPreview( rtk_behavior self, ItemFlavor garmentFlav )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquipScreen_ShowCharacterModelPreview"></a>
### RTKCosmeticEquipScreen_ShowCharacterModelPreview

```
void RTKCosmeticEquipScreen_ShowCharacterModelPreview( rtk_behavior self, ItemFlavor characterSkinFlav )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquipScreen_ShowGenericPreview"></a>
### RTKCosmeticEquipScreen_ShowGenericPreview

```
void RTKCosmeticEquipScreen_ShowGenericPreview( rtk_behavior self, ItemFlavor itemFlav )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquipScreen_ShowImagePreview"></a>
### RTKCosmeticEquipScreen_ShowImagePreview

```
void RTKCosmeticEquipScreen_ShowImagePreview( rtk_behavior self, asset imagePreview )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquipScreen_ShowVideoPreview"></a>
### RTKCosmeticEquipScreen_ShowVideoPreview

```
void RTKCosmeticEquipScreen_ShowVideoPreview( rtk_behavior self, asset videoPreview )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquipScreen_ShowWeaponModelPreview"></a>
### RTKCosmeticEquipScreen_ShowWeaponModelPreview

```
void RTKCosmeticEquipScreen_ShowWeaponModelPreview( rtk_behavior self, ItemFlavor weaponSkinFlav )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticEquipScreenModel"></a>
### RTKCosmeticEquipScreenModel

```
struct RTKCosmeticEquipScreenModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

```
array<RTKCosmeticListItemModel> cosmeticList
int currentPreviewGUID = -1
int currentEquipGUID = -1
int currentHighlightGUID = -1
int favoriteGUID = -1
int tryUnlockGUID = -1
int categoryToggleGUID = -1
bool primaryButtonVisible = false
bool secondaryButtonVisible = false
bool tertiaryButtonVisible = false
string secondaryButtonText
string itemsOwnedText
asset imagePreview
asset videoPreview
string descText
```

<a id="RTKCosmeticInfoModel"></a>
### RTKCosmeticInfoModel

```
struct RTKCosmeticInfoModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/armory/components/rtk_cosmetic_info_widget.nut`

```
string itemName
string itemTierName
int itemTier
asset armoryIcon
string armoryIconTooltipText
string loreHeaderText
string loreText
string disclaimerText
RTKCosmeticPrestigeTierInfoModel& currentPrestigeTier
array<RTKCosmeticTagInfoModel> tagList
```

<a id="RTKCosmeticInfoWidget_OnDestroy"></a>
### RTKCosmeticInfoWidget_OnDestroy

```
void RTKCosmeticInfoWidget_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/components/rtk_cosmetic_info_widget.nut`

<a id="RTKCosmeticInfoWidget_OnInitialize"></a>
### RTKCosmeticInfoWidget_OnInitialize

```
void RTKCosmeticInfoWidget_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/components/rtk_cosmetic_info_widget.nut`

<a id="RTKCosmeticInfoWidget_Properties"></a>
### RTKCosmeticInfoWidget_Properties

```
struct RTKCosmeticInfoWidget_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/armory/components/rtk_cosmetic_info_widget.nut`

```
int flavGUID
```

<a id="RTKCosmeticListItemButton_OnInitialize"></a>
### RTKCosmeticListItemButton_OnInitialize

```
void RTKCosmeticListItemButton_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKCosmeticListItemButton_Properties"></a>
### RTKCosmeticListItemButton_Properties

```
struct RTKCosmeticListItemButton_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

```
string screenModelPath
int state
int flavGUID
bool isCategory
bool isCategoryOpen
rtk_behavior buttonBehavior
```

<a id="RTKCosmeticListItemModel"></a>
### RTKCosmeticListItemModel

```
struct RTKCosmeticListItemModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

```
int flavGUID
bool isCategory
bool isCategoryOpen
array<int> categoryContentGUIDs
int parentCategoryGUID = -1
int state
string name
int quality
int subQuality
asset eventIcon
string actionText
bool isFavorite
bool hasVisualFlair
bool isNewlyAdded
bool hasOffer
string toolTipText
string modelPath
```

<a id="RTKCosmeticOfferModel"></a>
### RTKCosmeticOfferModel

```
struct RTKCosmeticOfferModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/armory/components/rtk_cosmetic_offers_widget.nut`

```
string offerTitle
int offerRarity
asset offerImage
asset auxIconImage
string priceText
string originalPriceText
int expireTime
```

<a id="RTKCosmeticOfferPipModel"></a>
### RTKCosmeticOfferPipModel

```
struct RTKCosmeticOfferPipModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/armory/components/rtk_cosmetic_offers_widget.nut`

```
bool isActive
```

<a id="RTKCosmeticPrestigeTierInfoModel"></a>
### RTKCosmeticPrestigeTierInfoModel

```
struct RTKCosmeticPrestigeTierInfoModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/armory/components/rtk_cosmetic_info_widget.nut`

```
string challengeText
int challengeProgress = 1
int challengeGoal = 1
array<RTKCosmeticPrestigeTierRewardModel> rewards
```

<a id="RTKCosmeticPrestigeTierRewardModel"></a>
### RTKCosmeticPrestigeTierRewardModel

```
struct RTKCosmeticPrestigeTierRewardModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/armory/components/rtk_cosmetic_info_widget.nut`

```
bool rewardUnlocked
string rewardText
```

<a id="RTKCosmeticStoreOffers_ShouldOfferBeShown"></a>
### RTKCosmeticStoreOffers_ShouldOfferBeShown

```
bool RTKCosmeticStoreOffers_ShouldOfferBeShown( ItemFlavor itemFlav, string location, GRXScriptOffer scriptOffer )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/components/rtk_cosmetic_offers_widget.nut`

<a id="RTKCosmeticStoreOffers_Telemetry_ClearLastOfferOpened"></a>
### RTKCosmeticStoreOffers_Telemetry_ClearLastOfferOpened

```
void RTKCosmeticStoreOffers_Telemetry_ClearLastOfferOpened(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/components/rtk_cosmetic_offers_widget.nut`

<a id="RTKCosmeticStoreOffers_Telemetry_GetLastOfferOpened"></a>
### RTKCosmeticStoreOffers_Telemetry_GetLastOfferOpened

```
string RTKCosmeticStoreOffers_Telemetry_GetLastOfferOpened(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/components/rtk_cosmetic_offers_widget.nut`

<a id="RTKCosmeticStoreOffers_Telemetry_SendPurchaseEvent"></a>
### RTKCosmeticStoreOffers_Telemetry_SendPurchaseEvent

```
void RTKCosmeticStoreOffers_Telemetry_SendPurchaseEvent( string offerAlias )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/components/rtk_cosmetic_offers_widget.nut`

<a id="RTKCosmeticStoreOffersModel"></a>
### RTKCosmeticStoreOffersModel

```
struct RTKCosmeticStoreOffersModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/armory/components/rtk_cosmetic_offers_widget.nut`

```
RTKCosmeticOfferModel& currentOffer
array<RTKCosmeticOfferPipModel> pipList
```

<a id="RTKCosmeticStoreOffersWidget_OnDestroy"></a>
### RTKCosmeticStoreOffersWidget_OnDestroy

```
void RTKCosmeticStoreOffersWidget_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/components/rtk_cosmetic_offers_widget.nut`

<a id="RTKCosmeticStoreOffersWidget_OnInitialize"></a>
### RTKCosmeticStoreOffersWidget_OnInitialize

```
void RTKCosmeticStoreOffersWidget_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/components/rtk_cosmetic_offers_widget.nut`

<a id="RTKCosmeticStoreOffersWidget_Properties"></a>
### RTKCosmeticStoreOffersWidget_Properties

```
struct RTKCosmeticStoreOffersWidget_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/armory/components/rtk_cosmetic_offers_widget.nut`

```
int flavGUID
int currentOfferIndex
rtk_behavior buttonBehavior
rtk_behavior inputBehavior
```

<a id="RTKCosmeticTagInfoModel"></a>
### RTKCosmeticTagInfoModel

```
struct RTKCosmeticTagInfoModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/armory/components/rtk_cosmetic_info_widget.nut`

```
string tagText
vector tagTextColor = <1.0, 1.0, 1.0>
asset auxIcon1
asset auxIcon2
```

<a id="RTKCrossProgressionFlowModel"></a>
### RTKCrossProgressionFlowModel

```
struct RTKCrossProgressionFlowModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/cross_progression/rtk_cross_progression.nut`

```
int state
```

<a id="RTKCrossProgressionPanel_OnDestroy"></a>
### RTKCrossProgressionPanel_OnDestroy

```
void RTKCrossProgressionPanel_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/cross_progression/rtk_cross_progression.nut`

<a id="RTKCrossProgressionPanel_OnInitialize"></a>
### RTKCrossProgressionPanel_OnInitialize

```
void RTKCrossProgressionPanel_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/cross_progression/rtk_cross_progression.nut`

<a id="RTKCrossProgressionPanel_Properties"></a>
### RTKCrossProgressionPanel_Properties

```
struct RTKCrossProgressionPanel_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/cross_progression/rtk_cross_progression.nut`

```
rtk_behavior migrateButton
rtk_behavior faqButton
rtk_behavior continueButton
```

<a id="RTKCrossProgressionPanel_SetDialogHeight"></a>
### RTKCrossProgressionPanel_SetDialogHeight

```
void RTKCrossProgressionPanel_SetDialogHeight(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/cross_progression/rtk_cross_progression.nut`

<a id="RTKCrossProgressionPanel_SetHeader"></a>
### RTKCrossProgressionPanel_SetHeader

```
void RTKCrossProgressionPanel_SetHeader(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/cross_progression/rtk_cross_progression.nut`

<a id="RTKCrossProgressionPanel_UpdateDataModel"></a>
### RTKCrossProgressionPanel_UpdateDataModel

```
void RTKCrossProgressionPanel_UpdateDataModel(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/cross_progression/rtk_cross_progression.nut`

<a id="RTKCupCardEntry"></a>
### RTKCupCardEntry

```
struct RTKCupCardEntry
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/rtk_apex_cup_card_controller.nut`

```
int score
int lowerBound
int upperBound
int gamesPlayed
bool isTop100
```

<a id="RTKCupInfoPoints"></a>
### RTKCupInfoPoints

```
struct RTKCupInfoPoints
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/tabs/rtk_cup_info_points.nut`

```
bool isCupRanked
array< RTKSummaryBreakdownRowModel > pointList1
array< RTKSummaryBreakdownRowModel > pointList2
array< RTKSummaryBreakdownRowModel > additionalList
```

<a id="RTKCupInfoPoints_OnDestroy"></a>
### RTKCupInfoPoints_OnDestroy

```
void RTKCupInfoPoints_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/tabs/rtk_cup_info_points.nut`

<a id="RTKCupInfoPoints_OnInitialize"></a>
### RTKCupInfoPoints_OnInitialize

```
void RTKCupInfoPoints_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/tabs/rtk_cup_info_points.nut`

<a id="RTKCupInfoTiers"></a>
### RTKCupInfoTiers

```
struct RTKCupInfoTiers
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/tabs/rtk_cup_info_tiers.nut`

```
array< RTKCupTierCard > tierList
```

<a id="RTKCupInfoTiers_OnDestroy"></a>
### RTKCupInfoTiers_OnDestroy

```
void RTKCupInfoTiers_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/tabs/rtk_cup_info_tiers.nut`

<a id="RTKCupInfoTiers_OnInitialize"></a>
### RTKCupInfoTiers_OnInitialize

```
void RTKCupInfoTiers_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/tabs/rtk_cup_info_tiers.nut`

<a id="RTKCupOverview"></a>
### RTKCupOverview

```
struct RTKCupOverview
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/rtk_apex_cup_overview.nut`

```
int state
SettingsAssetGUID calEvent
SettingsAssetGUID cupID
```

<a id="RTKCupRulesModel"></a>
### RTKCupRulesModel

```
struct RTKCupRulesModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/rtk_apex_cup_overview.nut`

```
string bulletpointText
string textArgs
bool visible
```

<a id="RTKCupTierCard"></a>
### RTKCupTierCard

```
struct RTKCupTierCard
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/tabs/rtk_cup_info_tiers.nut`

```
int tierIndex
string tierReward
string tierPercentage
SettingsAssetGUID cupID
```

<a id="RTKCurrencyDisplayModel"></a>
### RTKCurrencyDisplayModel

```
struct RTKCurrencyDisplayModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/components/rtk_currency_widget.nut`

```
asset currencyIcon
int currencyAmount
```

<a id="RTKCurrencyWidget_OnDestroy"></a>
### RTKCurrencyWidget_OnDestroy

```
void RTKCurrencyWidget_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/components/rtk_currency_widget.nut`

<a id="RTKCurrencyWidget_OnInitialize"></a>
### RTKCurrencyWidget_OnInitialize

```
void RTKCurrencyWidget_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/components/rtk_currency_widget.nut`

<a id="RTKCurrencyWidgetModel"></a>
### RTKCurrencyWidgetModel

```
struct RTKCurrencyWidgetModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/components/rtk_currency_widget.nut`

```
array<RTKCurrencyDisplayModel> currencyDisplays
```

<a id="RTKCursorInteract_AddOnHoverEnterListener"></a>
### RTKCursorInteract_AddOnHoverEnterListener

```
int RTKCursorInteract_AddOnHoverEnterListener( rtk_behavior self, void functionref() handler )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_cursor_interact.nut`

<a id="RTKCursorInteract_AddOnHoverLeaveListener"></a>
### RTKCursorInteract_AddOnHoverLeaveListener

```
int RTKCursorInteract_AddOnHoverLeaveListener( rtk_behavior self, void functionref() handler )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_cursor_interact.nut`

<a id="RTKCursorInteract_AddOnKeyCodePressedListener"></a>
### RTKCursorInteract_AddOnKeyCodePressedListener

```
int RTKCursorInteract_AddOnKeyCodePressedListener( rtk_behavior self, void functionref( int ) handler )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_cursor_interact.nut`

<a id="RTKCursorInteract_AddOnMouseWheeledListener"></a>
### RTKCursorInteract_AddOnMouseWheeledListener

```
int RTKCursorInteract_AddOnMouseWheeledListener( rtk_behavior self, void functionref( float ) handler )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_cursor_interact.nut`

<a id="RTKCursorInteract_AutoSubscribeMouseWheeledListener"></a>
### RTKCursorInteract_AutoSubscribeMouseWheeledListener

```
void RTKCursorInteract_AutoSubscribeMouseWheeledListener( rtk_behavior parentSelf, rtk_behavior self, void functionref( float ) handler )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_cursor_interact.nut`

<a id="RTKCursorInteract_AutoSubscribeOnHoverEnterListener"></a>
### RTKCursorInteract_AutoSubscribeOnHoverEnterListener

```
void RTKCursorInteract_AutoSubscribeOnHoverEnterListener( rtk_behavior parentSelf, rtk_behavior self, void functionref() handler )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_cursor_interact.nut`

<a id="RTKCursorInteract_AutoSubscribeOnHoverLeaveListener"></a>
### RTKCursorInteract_AutoSubscribeOnHoverLeaveListener

```
void RTKCursorInteract_AutoSubscribeOnHoverLeaveListener( rtk_behavior parentSelf, rtk_behavior self, void functionref() handler )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_cursor_interact.nut`

<a id="RTKCursorInteract_AutoSubscribeOnKeyCodePressedListener"></a>
### RTKCursorInteract_AutoSubscribeOnKeyCodePressedListener

```
void RTKCursorInteract_AutoSubscribeOnKeyCodePressedListener( rtk_behavior parentSelf, rtk_behavior self, void functionref( int ) handler )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_cursor_interact.nut`

<a id="RTKCursorInteract_OnHoverEnter"></a>
### RTKCursorInteract_OnHoverEnter

```
void RTKCursorInteract_OnHoverEnter( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_cursor_interact.nut`

<a id="RTKCursorInteract_OnHoverLeave"></a>
### RTKCursorInteract_OnHoverLeave

```
void RTKCursorInteract_OnHoverLeave( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_cursor_interact.nut`

<a id="RTKCursorInteract_OnInitialize"></a>
### RTKCursorInteract_OnInitialize

```
void RTKCursorInteract_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_cursor_interact.nut`

<a id="RTKCursorInteract_OnKeyCodePressed"></a>
### RTKCursorInteract_OnKeyCodePressed

```
bool RTKCursorInteract_OnKeyCodePressed( rtk_behavior self, int code )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_cursor_interact.nut`

<a id="RTKCursorInteract_OnMouseWheeled"></a>
### RTKCursorInteract_OnMouseWheeled

```
bool RTKCursorInteract_OnMouseWheeled( rtk_behavior self, float delta )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_cursor_interact.nut`

<a id="RTKCursorInteract_Properties"></a>
### RTKCursorInteract_Properties

```
struct RTKCursorInteract_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/rtk_cursor_interact.nut`

```
bool mouseEnabled = true
bool controllerEnabled = true
bool absorbOnMouseWheeled = true
bool absorbOnKeyCodePressed = true
bool allowKeyCodeInputModeBypass = false
bool allowControllerMouseWheel = false
void functionref( float ) onMouseWheeled
void functionref( int ) onKeyCodePressed
void functionref() onHoverEnter
void functionref() onHoverLeave
```

<a id="RTKCursorInteract_RemoveOnHoverEnterListener"></a>
### RTKCursorInteract_RemoveOnHoverEnterListener

```
void RTKCursorInteract_RemoveOnHoverEnterListener( rtk_behavior self, int HandlerID )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_cursor_interact.nut`

<a id="RTKCursorInteract_RemoveOnHoverLeaveListener"></a>
### RTKCursorInteract_RemoveOnHoverLeaveListener

```
void RTKCursorInteract_RemoveOnHoverLeaveListener( rtk_behavior self, int HandlerID )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_cursor_interact.nut`

<a id="RTKCursorInteract_RemoveOnKeyCodePressedListener"></a>
### RTKCursorInteract_RemoveOnKeyCodePressedListener

```
void RTKCursorInteract_RemoveOnKeyCodePressedListener( rtk_behavior self, int HandlerID )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_cursor_interact.nut`

<a id="RTKCursorInteract_RemoveOnMouseWheeledListener"></a>
### RTKCursorInteract_RemoveOnMouseWheeledListener

```
void RTKCursorInteract_RemoveOnMouseWheeledListener( rtk_behavior self, int HandlerID )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_cursor_interact.nut`

<a id="RTKDataModelType_CreateStruct"></a>
### RTKDataModelType_CreateStruct

```
rtk_struct RTKDataModelType_CreateStruct( string type = "", string propertyName = "", string structType = "", array< string > parentPropertyNames = [] )
```
- kind script; VM CLIENT, UI; family rtk; source `scripts/vscripts/rtk/_rtk_data_model.nut`

<a id="RTKDataModelType_DestroyStruct"></a>
### RTKDataModelType_DestroyStruct

```
void RTKDataModelType_DestroyStruct( string type = "", string propertyName = "", array< string > parentPropertyNames = [] )
```
- kind script; VM CLIENT, UI; family rtk; source `scripts/vscripts/rtk/_rtk_data_model.nut`

<a id="RTKDataModelType_GetDataPath"></a>
### RTKDataModelType_GetDataPath

```
string RTKDataModelType_GetDataPath( string type = "", string propertyName = "", bool includeRoot = true, array< string > parentPropertyNames = [] )
```
- kind script; VM CLIENT, UI; family rtk; source `scripts/vscripts/rtk/_rtk_data_model.nut`

<a id="RTKDataModelType_GetOrCreateStruct"></a>
### RTKDataModelType_GetOrCreateStruct

```
rtk_struct RTKDataModelType_GetOrCreateStruct( string type = "", string propertyName = "", string structType = "", array< string > parentPropertyNames = [] )
```
- kind script; VM CLIENT, UI; family rtk; source `scripts/vscripts/rtk/_rtk_data_model.nut`

<a id="RTKDataModelType_GetStruct"></a>
### RTKDataModelType_GetStruct

```
rtk_struct ornull RTKDataModelType_GetStruct( string type = "", string propertyName = "", bool includeRoot = true, array< string > parentPropertyNames = [] )
```
- kind script; VM CLIENT, UI; family rtk; source `scripts/vscripts/rtk/_rtk_data_model.nut`

<a id="RTKDeathScreenSquadSummary_OnDestroy"></a>
### RTKDeathScreenSquadSummary_OnDestroy

```
void RTKDeathScreenSquadSummary_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/end_match_flow/rtk_death_screen_squad_summary.nut`

<a id="RTKDeathScreenSquadSummary_OnInitialize"></a>
### RTKDeathScreenSquadSummary_OnInitialize

```
void RTKDeathScreenSquadSummary_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/end_match_flow/rtk_death_screen_squad_summary.nut`

<a id="RTKDeathScreenSquadSummary_PopulateData"></a>
### RTKDeathScreenSquadSummary_PopulateData

```
void RTKDeathScreenSquadSummary_PopulateData( string path = " " )
```
- kind script; VM CLIENT; family rtk; source `scripts/vscripts/rtk/menus/end_match_flow/rtk_death_screen_squad_summary.nut`

<a id="RTKDeathScreenSquadSummary_Properties"></a>
### RTKDeathScreenSquadSummary_Properties

```
struct RTKDeathScreenSquadSummary_Properties
```
- kind script; VM CLIENT, UI; family rtk; struct; source `scripts/vscripts/rtk/menus/end_match_flow/rtk_death_screen_squad_summary.nut`

```
rtk_panel summaryCardList
```

<a id="RTKDeepLinkButton_AddCallbackOnClick"></a>
### RTKDeepLinkButton_AddCallbackOnClick

```
void RTKDeepLinkButton_AddCallbackOnClick( rtk_behavior self, void functionref() callback )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/buttons/rtk_deeplink_button.nut`

<a id="RTKDeepLinkButton_OnInitialize"></a>
### RTKDeepLinkButton_OnInitialize

```
void RTKDeepLinkButton_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/buttons/rtk_deeplink_button.nut`

<a id="RTKDeepLinkButton_Properties"></a>
### RTKDeepLinkButton_Properties

```
struct RTKDeepLinkButton_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/buttons/rtk_deeplink_button.nut`

```
rtk_behavior buttonBehavior
string link = ""
string linkType = ""
string fromPageId = ""
int messageType = 0
int carouselIndex = 0
```

<a id="RTKDeepLinkButton_RemoveCallbackOnClick"></a>
### RTKDeepLinkButton_RemoveCallbackOnClick

```
void RTKDeepLinkButton_RemoveCallbackOnClick( rtk_behavior self, void functionref() callback )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/buttons/rtk_deeplink_button.nut`

<a id="RTKDirectionalNavigation_IsEnabled"></a>
### RTKDirectionalNavigation_IsEnabled

```
bool RTKDirectionalNavigation_IsEnabled( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_directional_navigation.nut`

<a id="RTKDirectionalNavigation_OnDestroy"></a>
### RTKDirectionalNavigation_OnDestroy

```
void RTKDirectionalNavigation_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_directional_navigation.nut`

<a id="RTKDirectionalNavigation_OnInitialize"></a>
### RTKDirectionalNavigation_OnInitialize

```
void RTKDirectionalNavigation_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_directional_navigation.nut`

<a id="RTKDirectionalNavigation_OnRootFocused"></a>
### RTKDirectionalNavigation_OnRootFocused

```
void RTKDirectionalNavigation_OnRootFocused( rtk_behavior self, bool invokeEvent = false, bool resetFocusedButton = false )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_directional_navigation.nut`

<a id="RTKDirectionalNavigation_Properties"></a>
### RTKDirectionalNavigation_Properties

```
struct RTKDirectionalNavigation_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/rtk_directional_navigation.nut`

```
rtk_panel focusRoot
rtk_panel visibleRoot
rtk_panel buttonContainer1
rtk_panel buttonContainer2
bool dpadEnabled = false
bool rstickEnabled = false
bool keyboardEnabled = false
bool ignoreNestedButtons = false
bool playAnimations = true
int yPositionFudge = 0
int xOutOfBoundsFudge = 0
```

<a id="RTKDirectionalNavigation_SetEnabled"></a>
### RTKDirectionalNavigation_SetEnabled

```
void RTKDirectionalNavigation_SetEnabled( rtk_behavior self, bool enabled )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_directional_navigation.nut`

<a id="RTKDirectionalNavigation_SetNavFailedBottomCallback"></a>
### RTKDirectionalNavigation_SetNavFailedBottomCallback

```
void RTKDirectionalNavigation_SetNavFailedBottomCallback( rtk_behavior self, void functionref( ) callback )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_directional_navigation.nut`

<a id="RTKDirectionalNavigation_SetNavFailedLeftCallback"></a>
### RTKDirectionalNavigation_SetNavFailedLeftCallback

```
void RTKDirectionalNavigation_SetNavFailedLeftCallback( rtk_behavior self, void functionref( ) callback )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_directional_navigation.nut`

<a id="RTKDirectionalNavigation_SetNavFailedRightCallback"></a>
### RTKDirectionalNavigation_SetNavFailedRightCallback

```
void RTKDirectionalNavigation_SetNavFailedRightCallback( rtk_behavior self, void functionref( ) callback )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_directional_navigation.nut`

<a id="RTKDirectionalNavigation_SetNavFailedTopCallback"></a>
### RTKDirectionalNavigation_SetNavFailedTopCallback

```
void RTKDirectionalNavigation_SetNavFailedTopCallback( rtk_behavior self, void functionref( ) callback )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_directional_navigation.nut`

<a id="RTKDirectionalNavigation_SetOutOfBoundsBottomCallback"></a>
### RTKDirectionalNavigation_SetOutOfBoundsBottomCallback

```
void RTKDirectionalNavigation_SetOutOfBoundsBottomCallback( rtk_behavior self, void functionref( ) callback )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_directional_navigation.nut`

<a id="RTKDirectionalNavigation_SetOutOfBoundsLeftCallback"></a>
### RTKDirectionalNavigation_SetOutOfBoundsLeftCallback

```
void RTKDirectionalNavigation_SetOutOfBoundsLeftCallback( rtk_behavior self, void functionref( ) callback )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_directional_navigation.nut`

<a id="RTKDirectionalNavigation_SetOutOfBoundsRightCallback"></a>
### RTKDirectionalNavigation_SetOutOfBoundsRightCallback

```
void RTKDirectionalNavigation_SetOutOfBoundsRightCallback( rtk_behavior self, void functionref( ) callback )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_directional_navigation.nut`

<a id="RTKDirectionalNavigation_SetOutOfBoundsTopCallback"></a>
### RTKDirectionalNavigation_SetOutOfBoundsTopCallback

```
void RTKDirectionalNavigation_SetOutOfBoundsTopCallback( rtk_behavior self, void functionref( ) callback )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_directional_navigation.nut`

<a id="RTKEventShopModel"></a>
### RTKEventShopModel

```
struct RTKEventShopModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/events/rtk_event_shop_controller.nut`

```
string currentPageTitle
string eventTitleText
string name
string remainingDays
int titleEndTimestamp
string titleCounterLocalizationString
vector titleCounterColor
asset mainIcon
int currencyInWallet
asset currencyIcon
string currencyShortName
string currencyLongName
vector barsColor
vector tooltipsColor
SettingsAssetGUID calEventShop
string gridTitle
string rewardsTitle
array<RTKEventShopOfferItemModel> offers
array<RTKEventShopTierModel> tiers
RTKEventShopTooltipInfoModel& tooltipInfo
```

<a id="RTKEventShopOfferItemModel"></a>
### RTKEventShopOfferItemModel

```
struct RTKEventShopOfferItemModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/events/rtk_event_shop_controller.nut`

```
string title
string description
int price
int quantity
asset icon
bool isSweepstakes
bool isGenericIcon
int quality
int state
bool isRecurring
bool isAvailable
bool isOwned
bool canAfford
```

<a id="RTKEventShopPanel_OnDestroy"></a>
### RTKEventShopPanel_OnDestroy

```
void RTKEventShopPanel_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/rtk_event_shop_controller.nut`

<a id="RTKEventShopPanel_OnInitialize"></a>
### RTKEventShopPanel_OnInitialize

```
void RTKEventShopPanel_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/rtk_event_shop_controller.nut`

<a id="RTKEventShopPanel_Properties"></a>
### RTKEventShopPanel_Properties

```
struct RTKEventShopPanel_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/events/rtk_event_shop_controller.nut`

```
rtk_panel offersGrid
rtk_panel tierList
rtk_behavior challengesGridButton
```

<a id="RTKEventShopTierDialogPanel_OnInitialize"></a>
### RTKEventShopTierDialogPanel_OnInitialize

```
void RTKEventShopTierDialogPanel_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/rtk_event_shop_tier_dialog_controller.nut`

<a id="RTKEventShopTierDialogPanel_Properties"></a>
### RTKEventShopTierDialogPanel_Properties

```
struct RTKEventShopTierDialogPanel_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/events/rtk_event_shop_tier_dialog_controller.nut`

```
rtk_panel backButton
rtk_panel radioPlayButton
rtk_panel challengesButton
```

<a id="RTKEventShopTierModel"></a>
### RTKEventShopTierModel

```
struct RTKEventShopTierModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/events/rtk_event_shop_controller.nut`

```
asset badgeIcon
asset loadscreenIcon
int accumulatedCurrency
int unlockValue
float progress
string progressText
bool isLocked
string radioPlayGUID
int tier
array<RTKTierModalInfo> modalData
```

<a id="RTKEventShopTooltipInfoModel"></a>
### RTKEventShopTooltipInfoModel

```
struct RTKEventShopTooltipInfoModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/events/rtk_event_shop_controller.nut`

```
string titleText
string subtitleText
string bodyText
string additionalText
string actionText
vector titleColor
vector bodyTextAltColor
vector additionalTextAltColor
asset icon
bool isTitleVisible
bool isSubtitleVisible
bool isActionTextVisible
bool isAdditionalTextVisible
bool isIconVisible
```

<a id="RTKEventsPanel_OnDestroy"></a>
### RTKEventsPanel_OnDestroy

```
void RTKEventsPanel_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/rtk_events_panel_controller.nut`

<a id="RTKEventsPanel_OnInitialize"></a>
### RTKEventsPanel_OnInitialize

```
void RTKEventsPanel_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/rtk_events_panel_controller.nut`

<a id="RTKEventsPanel_OpenFeatureTutorial"></a>
### RTKEventsPanel_OpenFeatureTutorial

```
void RTKEventsPanel_OpenFeatureTutorial( string ruleSet )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/rtk_events_panel_controller.nut`

<a id="RTKEventsPanel_Properties"></a>
### RTKEventsPanel_Properties

```
struct RTKEventsPanel_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/events/rtk_events_panel_controller.nut`

```
rtk_panel verticalContainerContext
rtk_behavior paginationBehavior
```

<a id="RTKEventsPanelController_SendPageViewEventOffer"></a>
### RTKEventsPanelController_SendPageViewEventOffer

```
void RTKEventsPanelController_SendPageViewEventOffer( rtk_behavior self, int buttonIndex, string offerName, bool isReward = false )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/rtk_events_panel_controller.nut`

<a id="RTKEventsPanelController_SendPageViewInfoPage"></a>
### RTKEventsPanelController_SendPageViewInfoPage

```
void RTKEventsPanelController_SendPageViewInfoPage( string infoPageName )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/rtk_events_panel_controller.nut`

<a id="RTKEventsPanelController_SendPageViewPurchaseDialog"></a>
### RTKEventsPanelController_SendPageViewPurchaseDialog

```
void RTKEventsPanelController_SendPageViewPurchaseDialog( bool asGift )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/rtk_events_panel_controller.nut`

<a id="RTKEventsPrizeTracker_Model"></a>
### RTKEventsPrizeTracker_Model

```
struct RTKEventsPrizeTracker_Model
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/events/prize_tracker/rtk_events_prize_tracker_controller.nut`

```
SettingsAssetGUID calEventBuffet
```

<a id="RTKEventsPrizeTrackerBadge_Model"></a>
### RTKEventsPrizeTrackerBadge_Model

```
struct RTKEventsPrizeTrackerBadge_Model
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/events/prize_tracker/rtk_events_prize_tracker_controller.nut`

```
asset badgeRuiAsset = $""
asset imageAsset = $""
int tier = 0
string badgeTitle = ""
string badgeDescription = ""
string badgeAdditionalText = ""
string badgeActionText = ""
bool isOwned = false
SettingsAssetGUID calEventBuffet
```

<a id="RTKEventsPrizeTrackerBadgePanel_Model"></a>
### RTKEventsPrizeTrackerBadgePanel_Model

```
struct RTKEventsPrizeTrackerBadgePanel_Model
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/events/prize_tracker/rtk_events_prize_tracker_controller.nut`

```
array<RTKEventsPrizeTrackerBadge_Model> badges
string badgesOwned = ""
string badgesAvailable = ""
```

<a id="RTKEventsPrizeTrackerChaseItem_Model"></a>
### RTKEventsPrizeTrackerChaseItem_Model

```
struct RTKEventsPrizeTrackerChaseItem_Model
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/events/prize_tracker/rtk_events_prize_tracker_controller.nut`

```
bool chaseItemOwned = false
```

<a id="RTKEventsPrizeTrackerItemInfo_Model"></a>
### RTKEventsPrizeTrackerItemInfo_Model

```
struct RTKEventsPrizeTrackerItemInfo_Model
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/events/prize_tracker/rtk_events_prize_tracker_controller.nut`

```
string name = ""
string itemTypeDescription = ""
int quality = 0
```

<a id="RTKEventsPrizeTrackerPanel_OnDestroy"></a>
### RTKEventsPrizeTrackerPanel_OnDestroy

```
void RTKEventsPrizeTrackerPanel_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/prize_tracker/rtk_events_prize_tracker_controller.nut`

<a id="RTKEventsPrizeTrackerPanel_OnInitialize"></a>
### RTKEventsPrizeTrackerPanel_OnInitialize

```
void RTKEventsPrizeTrackerPanel_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/prize_tracker/rtk_events_prize_tracker_controller.nut`

<a id="RTKEventsPrizeTrackerPanel_Properties"></a>
### RTKEventsPrizeTrackerPanel_Properties

```
struct RTKEventsPrizeTrackerPanel_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/events/prize_tracker/rtk_events_prize_tracker_controller.nut`

```
rtk_panel rewardsContainer
rtk_panel viewChallengesButton
rtk_panel chaseItem
```

<a id="RTKEventsPrizeTrackerPanel_UpdatePresentationModel"></a>
### RTKEventsPrizeTrackerPanel_UpdatePresentationModel

```
void RTKEventsPrizeTrackerPanel_UpdatePresentationModel( ItemFlavor ornull rewardFlav = null, string itemName = "", string itemDescription = "" )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/prize_tracker/rtk_events_prize_tracker_controller.nut`

<a id="RTKEventsPrizeTrackerProgressPip_Model"></a>
### RTKEventsPrizeTrackerProgressPip_Model

```
struct RTKEventsPrizeTrackerProgressPip_Model
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/events/prize_tracker/rtk_events_prize_tracker_controller.nut`

```
float progress = 0.0
string pointsRequired = ""
int width = 110
bool doubleSided = false
vector progressBarColor = <1,1,1>
vector rewardThemeColor = <1,1,1>
```

<a id="RTKEventsPrizeTrackerRewardItem_Model"></a>
### RTKEventsPrizeTrackerRewardItem_Model

```
struct RTKEventsPrizeTrackerRewardItem_Model
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/events/prize_tracker/rtk_events_prize_tracker_controller.nut`

```
bool isOwned = false
bool isBottomText = false
bool isLeftText = false
asset unownedAsset = $""
asset ownedAsset = $""
asset rewardAsset = $""
asset dividerAsset = $""
int prefabIndex = 0
int rarityTier = 0
string rewardText = ""
string rewardDescription = ""
string rewardTitle = ""
string rewardActionText = ""
string rewardAdditionalText = ""
vector checkMarkColor = <1,1,1>
```

<a id="RTKEventsPrizeTrackerRewardPanel_Model"></a>
### RTKEventsPrizeTrackerRewardPanel_Model

```
struct RTKEventsPrizeTrackerRewardPanel_Model
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/events/prize_tracker/rtk_events_prize_tracker_controller.nut`

```
string rewardsOwned = ""
string rewardsAvailable = ""
string pointsAcquired = ""
string pointsAvailable = ""
int startPageIndex = 0
array<RTKEventsPrizeTrackerRewardItem_Model> rewards
array<RTKEventsPrizeTrackerProgressPip_Model> progressBars
```

<a id="RTKEventsPrizeTrackerTitle_Model"></a>
### RTKEventsPrizeTrackerTitle_Model

```
struct RTKEventsPrizeTrackerTitle_Model
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/events/prize_tracker/rtk_events_prize_tracker_controller.nut`

```
int endTime = 0
```

<a id="RTKExecutionsScreenModel"></a>
### RTKExecutionsScreenModel

```
struct RTKExecutionsScreenModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/armory/rtk_armory_executions_controller.nut`

```
string requirementDescription
bool requirementMet
bool restricted
```

<a id="RTKExternalImage_OnDestroy"></a>
### RTKExternalImage_OnDestroy

```
void RTKExternalImage_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/components/rtk_external_image.nut`

<a id="RTKExternalImage_OnInitialize"></a>
### RTKExternalImage_OnInitialize

```
void RTKExternalImage_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/components/rtk_external_image.nut`

<a id="RTKExternalImage_OnUpdate"></a>
### RTKExternalImage_OnUpdate

```
void RTKExternalImage_OnUpdate( rtk_behavior self, float deltaTime )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/components/rtk_external_image.nut`

<a id="RTKExternalImage_Properties"></a>
### RTKExternalImage_Properties

```
struct RTKExternalImage_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/components/rtk_external_image.nut`

```
string imageRef = ""
asset fallbackImage = $""
int pakType = 1
```

<a id="RTKFooterButton_OnInitialize"></a>
### RTKFooterButton_OnInitialize

```
void RTKFooterButton_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/footer/rtk_footer_button.nut`

<a id="RTKFooterButton_Properties"></a>
### RTKFooterButton_Properties

```
struct RTKFooterButton_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/footer/rtk_footer_button.nut`

```
rtk_behavior button
int activateGUID = -1
```

<a id="RTKFooterData"></a>
### RTKFooterData

```
struct RTKFooterData
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/footer/rtk_footers.nut`

```
int gamepadButton
string gamepadLabel
int keyboardButton
string keyboardLabel
bool functionref() validateFunc
int activateGUID = -1
bool routeNavigationEdge = false
string routeDestinationUrl = ""
string routeSourceUrl = ""
string routeActionName = ""
```

<a id="RTKFooterGroupItemModel"></a>
### RTKFooterGroupItemModel

```
struct RTKFooterGroupItemModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/footer/rtk_footers.nut`

```
string label
int gamepadButton
int keyboardButton
int activateGUID = -1
```

<a id="RTKFooterGroupModel"></a>
### RTKFooterGroupModel

```
struct RTKFooterGroupModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/footer/rtk_footers.nut`

```
array<RTKFooterGroupItemModel> items
```

<a id="RTKFooters_Add"></a>
### RTKFooters_Add

```
void RTKFooters_Add( int menuGUID, int group, int gamepadButton, string gamepadLabel, int keyboardButton, string keyboardLabel, void functionref( var ) activateFunc = null, bool functionref() validateFunc = null, table ornull routeNavigation = null )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/footer/rtk_footers.nut`

<a id="RTKFooters_Init"></a>
### RTKFooters_Init

```
void RTKFooters_Init(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/footer/rtk_footers.nut`

<a id="RTKFooters_OnFooterActivate"></a>
### RTKFooters_OnFooterActivate

```
void RTKFooters_OnFooterActivate( int activateGUID )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/footer/rtk_footers.nut`

<a id="RTKFooters_RemoveAll"></a>
### RTKFooters_RemoveAll

```
void RTKFooters_RemoveAll( int menuGUID )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/footer/rtk_footers.nut`

<a id="RTKFooters_Update"></a>
### RTKFooters_Update

```
void RTKFooters_Update(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/footer/rtk_footers.nut`

<a id="RTKFooters_UpdateDataModel"></a>
### RTKFooters_UpdateDataModel

```
void RTKFooters_UpdateDataModel( int menuGUID )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/footer/rtk_footers.nut`

<a id="RTKFreezeModelOnEnter_OnDestroy"></a>
### RTKFreezeModelOnEnter_OnDestroy

```
void RTKFreezeModelOnEnter_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_freeze_model_on_enter.nut`

<a id="RTKFreezeModelOnEnter_OnInitialize"></a>
### RTKFreezeModelOnEnter_OnInitialize

```
void RTKFreezeModelOnEnter_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_freeze_model_on_enter.nut`

<a id="RTKFreezeModelOnEnter_Properties"></a>
### RTKFreezeModelOnEnter_Properties

```
struct RTKFreezeModelOnEnter_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/rtk_freeze_model_on_enter.nut`

<a id="RTKFTUEMessage_OnDestroy"></a>
### RTKFTUEMessage_OnDestroy

```
void RTKFTUEMessage_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/play/components/rtk_play_ftue_message_controller.nut`

<a id="RTKFTUEMessage_OnInitialize"></a>
### RTKFTUEMessage_OnInitialize

```
void RTKFTUEMessage_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/play/components/rtk_play_ftue_message_controller.nut`

<a id="RTKFTUEMessage_SetData"></a>
### RTKFTUEMessage_SetData

```
void RTKFTUEMessage_SetData( RTKFTUEMessageModel data )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/play/components/rtk_play_ftue_message_controller.nut`

<a id="RTKFTUEMessageModel"></a>
### RTKFTUEMessageModel

```
struct RTKFTUEMessageModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/play/components/rtk_play_ftue_message_controller.nut`

```
string title
string description
```

<a id="RTKGameModeSelect_InitMetaData"></a>
### RTKGameModeSelect_InitMetaData

```
void RTKGameModeSelect_InitMetaData( string behaviorType, string structType )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_mode_select/rtk_game_mode_select_controller.nut`

<a id="RTKGameModeSelect_OnDestroy"></a>
### RTKGameModeSelect_OnDestroy

```
void RTKGameModeSelect_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_mode_select/rtk_game_mode_select_controller.nut`

<a id="RTKGameModeSelect_OnInitialize"></a>
### RTKGameModeSelect_OnInitialize

```
void RTKGameModeSelect_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_mode_select/rtk_game_mode_select_controller.nut`

<a id="RTKGameModeSelect_OnPreDestroy"></a>
### RTKGameModeSelect_OnPreDestroy

```
void RTKGameModeSelect_OnPreDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_mode_select/rtk_game_mode_select_controller.nut`

<a id="RTKGameModeSelect_Properties"></a>
### RTKGameModeSelect_Properties

```
struct RTKGameModeSelect_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/game_mode_select/rtk_game_mode_select_controller.nut`

```
rtk_panel content
rtk_behavior button
rtk_behavior directionalNavigation
```

<a id="RTKGameModeSelectApexCups_GetLockState"></a>
### RTKGameModeSelectApexCups_GetLockState

```
int RTKGameModeSelectApexCups_GetLockState( ItemFlavor cupEvent )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/rtk_gamemode_apex_cups.nut`

<a id="RTKGameModeSelectApexCups_OnDestroy"></a>
### RTKGameModeSelectApexCups_OnDestroy

```
void RTKGameModeSelectApexCups_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/rtk_gamemode_apex_cups.nut`

<a id="RTKGameModeSelectApexCups_OnInitialize"></a>
### RTKGameModeSelectApexCups_OnInitialize

```
void RTKGameModeSelectApexCups_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/rtk_gamemode_apex_cups.nut`

<a id="RTKGameModeSelectApexCups_Properties"></a>
### RTKGameModeSelectApexCups_Properties

```
struct RTKGameModeSelectApexCups_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/rtk_gamemode_apex_cups.nut`

```
rtk_behavior infoButton
```

<a id="RTKGameModeSelectControllerPanel_ModelStruct"></a>
### RTKGameModeSelectControllerPanel_ModelStruct

```
struct RTKGameModeSelectControllerPanel_ModelStruct
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/game_mode_select/rtk_game_mode_select_controller.nut`

```
array< RTKGameModeSelectPlaylistTab_Struct > tabs
int activeTab = 0
bool visible = false
bool isPartyLeader = false
int partySize = 0
bool showFTUEPrompt = false
bool showDevPrompt = false
bool centerContent = false
string featuredSlot = ""
string featuredSlotDisplayString = ""
bool hasCompletedTraining
bool hasCompletedPlayerOrientation
string headerText
string headerDescText
string map1Name
string map1Mode
asset map1Image
string map2Name
string map2Mode
asset map2Image
string map3Name
string map3Mode
asset map3Image
string map4Name
string map4Mode
asset map4Image
```

<a id="RTKGameModeSelectPlaylistButton_Struct"></a>
### RTKGameModeSelectPlaylistButton_Struct

```
struct RTKGameModeSelectPlaylistButton_Struct
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/game_mode_select/rtk_game_mode_select_controller.nut`

```
asset prefab = $" "
asset prefabAddon = $""
string name
string displayName
bool emblemOffset
string subDisplayName
string mapName
string modeName
string slotName
string scheduleName
string description
bool isFeatured
string featuredSlotDisplayString
asset panelImage
bool imageAssetTakeover = false
asset imageAsset
asset imageAsset1h
asset imageAsset2h
asset imageAsset3h
asset thumbnailAsset
asset emblemImage = $""
vector frameColor = < 0.3906, 0.4414, 0.4375 >
float frameColorLightness = -0.40
float squadSizeDefaultLightness = -0.50
RTKRankedBadgeModel& rankedBadge
string tooltipTitle
bool hidden
bool hovered = false
bool notHovered = true
bool disabled
bool locked
bool animateBG = true
bool showMoreInfo
bool showSelectMode
bool showViewChallenges
bool showRankedLadder
string lockedReason
string nextMapName
string nextModeName
int rotationEndTime = -1
int rankExpireEndTime = -1
int squadSizeEndTime = -1
int comingSoonTime = -1
string comingSoonName = ""
int abandonPenaltyEndTime = -1
int rankedRumbleLadderEndTime = -1
string rankedRumbleLadderString = ""
int gameModeSelectTileAction
array<RTKGameModeSelectPlaylistSquadSize_Struct> playlistSquadSizes
string ui_mode_select_tab_index
string ui_mode_select_tab_index_name
string ui_mode_select_tab_slot_index
string ui_mode_select_grid_height
string ui_mode_select_grid_height_min
string ui_mode_select_grid_height_max
string ui_mode_select_show_upcoming
string ui_mode_select_req_training
string ui_mode_select_req_orientation
string ui_mode_select_combine_key
string ui_mode_select_featured
string ui_mode_select_featured_slot
```

<a id="RTKGameModeSelectPlaylistSquadSize_Struct"></a>
### RTKGameModeSelectPlaylistSquadSize_Struct

```
struct RTKGameModeSelectPlaylistSquadSize_Struct
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/game_mode_select/rtk_game_mode_select_controller.nut`

```
string playlistName
string key
int squadSize
int queueSize
int partySize
int endTime = -1
bool available
int state
int fillState
asset icon
```

<a id="RTKGameModeSelectPlaylistTab_Struct"></a>
### RTKGameModeSelectPlaylistTab_Struct

```
struct RTKGameModeSelectPlaylistTab_Struct
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/game_mode_select/rtk_game_mode_select_controller.nut`

```
string displayName
int index
bool showRightSpacer
array< RTKGameModeSelectPlaylistButton_Struct > playlists
```

<a id="RTKGameTagModel"></a>
### RTKGameTagModel

```
struct RTKGameTagModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/rtk_apex_cup_overview.nut`

```
string tagText
```

<a id="RTKGridPoolingPaginated_OnDestroy"></a>
### RTKGridPoolingPaginated_OnDestroy

```
void RTKGridPoolingPaginated_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/components/rtk_grid_pooling_paginated_controller.nut`

<a id="RTKGridPoolingPaginated_OnInitialize"></a>
### RTKGridPoolingPaginated_OnInitialize

```
void RTKGridPoolingPaginated_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/components/rtk_grid_pooling_paginated_controller.nut`

<a id="RTKGridPoolingPaginated_Properties"></a>
### RTKGridPoolingPaginated_Properties

```
struct RTKGridPoolingPaginated_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/components/rtk_grid_pooling_paginated_controller.nut`

```
rtk_behavior paginationNav
rtk_behavior listBinder
int itemsPerPage = 1
int defaultStartPage = 0
```

<a id="RTKGridPoolingPaginatedPipModel"></a>
### RTKGridPoolingPaginatedPipModel

```
struct RTKGridPoolingPaginatedPipModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/components/rtk_grid_pooling_paginated_controller.nut`

```
array<RTKGridPoolingPaginationPip> navPipArray
```

<a id="RTKGridPoolingPaginationPip"></a>
### RTKGridPoolingPaginationPip

```
struct RTKGridPoolingPaginationPip
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/components/rtk_grid_pooling_paginated_controller.nut`

```
bool isActive = true
```

<a id="RTKHoldButton_OnInitialize"></a>
### RTKHoldButton_OnInitialize

```
void RTKHoldButton_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/buttons/rtk_hold_button.nut`

<a id="RTKHoldButton_OnPreDestroy"></a>
### RTKHoldButton_OnPreDestroy

```
void RTKHoldButton_OnPreDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/buttons/rtk_hold_button.nut`

<a id="RTKHoldButton_Properties"></a>
### RTKHoldButton_Properties

```
struct RTKHoldButton_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/buttons/rtk_hold_button.nut`

```
rtk_behavior buttonBehavior
float holdTimeSeconds = 0.4
float linearProgress
void functionref( rtk_behavior button, int keycode, int prevState ) onPressed
void functionref( rtk_behavior button, int keycode ) onCompletedHold
void functionref( rtk_behavior button, int keycode ) onInterrumptedHold
```

<a id="RTKImageCrossfader_FadeNewImage"></a>
### RTKImageCrossfader_FadeNewImage

```
void RTKImageCrossfader_FadeNewImage( rtk_behavior self, asset imageAsset, vector color = <1.0, 1.0, 1.0>, float duration = 0.5 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_image_crossfader.nut`

<a id="RTKImageCrossfader_FadeScrollNewImage"></a>
### RTKImageCrossfader_FadeScrollNewImage

```
void RTKImageCrossfader_FadeScrollNewImage( rtk_behavior self, asset imageAsset, vector color = <1.0, 1.0, 1.0>, float duration = 0.5, bool scrollDown = true )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_image_crossfader.nut`

<a id="RTKImageCrossfader_InitMetaData"></a>
### RTKImageCrossfader_InitMetaData

```
void RTKImageCrossfader_InitMetaData( string behaviorType, string structType )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_image_crossfader.nut`

<a id="RTKImageCrossfader_OnDestroy"></a>
### RTKImageCrossfader_OnDestroy

```
void RTKImageCrossfader_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_image_crossfader.nut`

<a id="RTKImageCrossfader_Properties"></a>
### RTKImageCrossfader_Properties

```
struct RTKImageCrossfader_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/rtk_image_crossfader.nut`

```
rtk_behavior animator
rtk_behavior imageBottom
rtk_behavior imageTop
```

<a id="RTKImageCrossfader_SetImage"></a>
### RTKImageCrossfader_SetImage

```
void RTKImageCrossfader_SetImage( rtk_behavior self, asset imageAsset, vector color = <1.0, 1.0, 1.0> )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_image_crossfader.nut`

<a id="RTKImageFit_OnInitialize"></a>
### RTKImageFit_OnInitialize

```
void RTKImageFit_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_image_fit.nut`

<a id="RTKImageFit_OnVisualChange"></a>
### RTKImageFit_OnVisualChange

```
void RTKImageFit_OnVisualChange( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_image_fit.nut`

<a id="RTKImageFit_Properties"></a>
### RTKImageFit_Properties

```
struct RTKImageFit_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/rtk_image_fit.nut`

```
vector pivot = < 0.5, 0.5, 0.0 >
bool useImageMask = false
bool scaleMask = true
bool runOnce = false
```

<a id="RTKImageProgressBar_OnDrawBegin"></a>
### RTKImageProgressBar_OnDrawBegin

```
void RTKImageProgressBar_OnDrawBegin( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rui_behaviors/rtk_image_progressbar.nut`

<a id="RTKImageProgressBar_OnInitialize"></a>
### RTKImageProgressBar_OnInitialize

```
void RTKImageProgressBar_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rui_behaviors/rtk_image_progressbar.nut`

<a id="RTKImageProgressBar_Properties"></a>
### RTKImageProgressBar_Properties

```
struct RTKImageProgressBar_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/rui_behaviors/rtk_image_progressbar.nut`

```
asset rui = $""
float current = 0
float max = 0
vector progressBarColor
vector progressBgColor
float progressBarAlpha
float progressBgAlpha
asset bgImage = $" "
asset fillImage = $" "
```

<a id="RTKInbox_OnDestroy"></a>
### RTKInbox_OnDestroy

```
void RTKInbox_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/inbox/rtk_inbox_controller.nut`

<a id="RTKInbox_OnInitialize"></a>
### RTKInbox_OnInitialize

```
void RTKInbox_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/inbox/rtk_inbox_controller.nut`

<a id="RTKInbox_Properties"></a>
### RTKInbox_Properties

```
struct RTKInbox_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/inbox/rtk_inbox_controller.nut`

```
rtk_behavior messages
rtk_behavior items
rtk_behavior previewGiftButton
rtk_behavior deeplinkButton
int previewIndex
```

<a id="RTKInboxMessageItemModel"></a>
### RTKInboxMessageItemModel

```
struct RTKInboxMessageItemModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/inbox/rtk_inbox_controller.nut`

```
int guid
int quality
int quantity
asset icon
bool isOwned
```

<a id="RTKInboxMessageModel"></a>
### RTKInboxMessageModel

```
struct RTKInboxMessageModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/inbox/rtk_inbox_controller.nut`

```
int trackingID
string title
string message
string date
int daysRemaining
int type
asset icon
array<RTKInboxMessageItemModel> items
string deeplink
string deeplinkType
string deeplinkText
bool isUrgent
bool isRead
bool isSelected
```

<a id="RTKInboxScreenModel"></a>
### RTKInboxScreenModel

```
struct RTKInboxScreenModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/inbox/rtk_inbox_controller.nut`

```
array<RTKInboxMessageModel> messages
RTKInboxMessageModel& preview
int unreadMessages
bool isEmpty
bool isFull
```

<a id="RTKIndividualItemInfo"></a>
### RTKIndividualItemInfo

```
struct RTKIndividualItemInfo
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/browse_loot_pool/rtk_browse_loot_pool_controller.nut`

```
string itemRarity
string itemType
string itemName
string itemOrigin
int itemQuality
bool itemIsOwned
```

<a id="RTKInspectScreen_ClearItemPreview"></a>
### RTKInspectScreen_ClearItemPreview

```
void RTKInspectScreen_ClearItemPreview( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/inspect/rtk_inspect_screen_controller.nut`

<a id="RTKInspectScreen_OnDestroy"></a>
### RTKInspectScreen_OnDestroy

```
void RTKInspectScreen_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/inspect/rtk_inspect_screen_controller.nut`

<a id="RTKInspectScreen_OnInitialize"></a>
### RTKInspectScreen_OnInitialize

```
void RTKInspectScreen_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/inspect/rtk_inspect_screen_controller.nut`

<a id="RTKInspectScreen_OverrideGiftingButtonFunction"></a>
### RTKInspectScreen_OverrideGiftingButtonFunction

```
void RTKInspectScreen_OverrideGiftingButtonFunction( rtk_behavior self, void functionref( rtk_behavior, int, int ) handler )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/inspect/rtk_inspect_screen_controller.nut`

<a id="RTKInspectScreen_OverrideOnPreviewGridIndexChanged"></a>
### RTKInspectScreen_OverrideOnPreviewGridIndexChanged

```
void RTKInspectScreen_OverrideOnPreviewGridIndexChanged( rtk_behavior self, void functionref() onPreviewGridIndexChangedhandler )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/inspect/rtk_inspect_screen_controller.nut`

<a id="RTKInspectScreen_OverridePurchaseButtonFunction"></a>
### RTKInspectScreen_OverridePurchaseButtonFunction

```
void RTKInspectScreen_OverridePurchaseButtonFunction( rtk_behavior self, void functionref( rtk_behavior, int, int ) handler )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/inspect/rtk_inspect_screen_controller.nut`

<a id="RTKInspectScreen_OverrideScreenDataModel"></a>
### RTKInspectScreen_OverrideScreenDataModel

```
void RTKInspectScreen_OverrideScreenDataModel( rtk_behavior self, void functionref() setScreenDataModelHandler = null )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/inspect/rtk_inspect_screen_controller.nut`

<a id="RTKInspectScreen_Properties"></a>
### RTKInspectScreen_Properties

```
struct RTKInspectScreen_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/inspect/rtk_inspect_screen_controller.nut`

```
string modelPath
rtk_behavior purchaseButton
rtk_behavior giftingButton
rtk_panel gridPanel
void functionref() onSetScreenDataModel
void functionref() onGridCreated
void functionref() onPreviewGridIndexChanged
```

<a id="RTKInspectScreen_SetDisclaimer1"></a>
### RTKInspectScreen_SetDisclaimer1

```
void RTKInspectScreen_SetDisclaimer1( rtk_behavior self, string disclaimer1Title, string disclaimer1Text )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/inspect/rtk_inspect_screen_controller.nut`

<a id="RTKInspectScreen_SetDisclaimer2"></a>
### RTKInspectScreen_SetDisclaimer2

```
void RTKInspectScreen_SetDisclaimer2( rtk_behavior self, string disclaimer2Text )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/inspect/rtk_inspect_screen_controller.nut`

<a id="RTKInspectScreen_SetIsGiftingEnabled"></a>
### RTKInspectScreen_SetIsGiftingEnabled

```
void RTKInspectScreen_SetIsGiftingEnabled( rtk_behavior self, bool isGiftingEnabled )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/inspect/rtk_inspect_screen_controller.nut`

<a id="RTKInspectScreen_SetSubtitle"></a>
### RTKInspectScreen_SetSubtitle

```
void RTKInspectScreen_SetSubtitle( rtk_behavior self, string subtitleText )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/inspect/rtk_inspect_screen_controller.nut`

<a id="RTKInspectScreen_ShowModelPreview"></a>
### RTKInspectScreen_ShowModelPreview

```
void RTKInspectScreen_ShowModelPreview( rtk_behavior self, ItemFlavor itemFlav, bool showFX = true )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/inspect/rtk_inspect_screen_controller.nut`

<a id="RTKInspectScreen_ShowVideoPreview"></a>
### RTKInspectScreen_ShowVideoPreview

```
void RTKInspectScreen_ShowVideoPreview( rtk_behavior self, asset videoPreview )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/inspect/rtk_inspect_screen_controller.nut`

<a id="RTKInspectScreen_UpdateGridItemSelectionStates"></a>
### RTKInspectScreen_UpdateGridItemSelectionStates

```
void RTKInspectScreen_UpdateGridItemSelectionStates( rtk_array items, int selectedIndex )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/inspect/rtk_inspect_screen_controller.nut`

<a id="RTKInspectScreenItemModel"></a>
### RTKInspectScreenItemModel

```
struct RTKInspectScreenItemModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/inspect/rtk_inspect_screen_controller.nut`

```
int guid
string name
asset icon
asset eventIcon
int state
int itemType
string itemTypeText
int quality
int quantity = 1
RTKCurrencyDisplayModel& price
int prestigeTier
int maxPrestigeTier
bool showArrows
bool isBaseItem
bool isLinked
bool isInBundle
bool isOwned
```

<a id="RTKInspectScreenModel"></a>
### RTKInspectScreenModel

```
struct RTKInspectScreenModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/inspect/rtk_inspect_screen_controller.nut`

```
RTKInspectScreenItemModel& previewItem
array<RTKInspectScreenItemModel> inspectItems
array<RTKInspectScreenItemModel> specialItems
int previewGridIndex
bool isPreviewingSpecialItem
string offerTitle
string offerSubtitle
string disclaimer1Title
string disclaimer1Text
string disclaimer2Text
string bundleInfoTypeText
asset videoPreview
bool canAfford
bool isGiftingEnabled
bool isGridEnabled
bool isPartOfEvent
bool isBundle
RTKInspectScreenPurchaseButtonModel& purchaseButton
```

<a id="RTKInspectScreenPurchaseButtonModel"></a>
### RTKInspectScreenPurchaseButtonModel

```
struct RTKInspectScreenPurchaseButtonModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/inspect/rtk_inspect_screen_controller.nut`

```
int state
string title
string subtitle
```

<a id="RTKIntrosScreenModel"></a>
### RTKIntrosScreenModel

```
struct RTKIntrosScreenModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/armory/rtk_armory_intros_controller.nut`

```
string requirementDescription
bool requirementMet
bool restricted
```

<a id="RTKItemDetailsControllerPanel_ModelStruct"></a>
### RTKItemDetailsControllerPanel_ModelStruct

```
struct RTKItemDetailsControllerPanel_ModelStruct
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/battlepass/rtk_item_details_controller.nut`

<a id="RTKItemDetailsControllerPanel_OnDestroy"></a>
### RTKItemDetailsControllerPanel_OnDestroy

```
void RTKItemDetailsControllerPanel_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/battlepass/rtk_item_details_controller.nut`

<a id="RTKItemDetailsControllerPanel_OnInitialize"></a>
### RTKItemDetailsControllerPanel_OnInitialize

```
void RTKItemDetailsControllerPanel_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/battlepass/rtk_item_details_controller.nut`

<a id="RTKItemDetailsControllerPanel_Properties"></a>
### RTKItemDetailsControllerPanel_Properties

```
struct RTKItemDetailsControllerPanel_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/battlepass/rtk_item_details_controller.nut`

<a id="RTKItemDetailsControllerPanel_SetItem"></a>
### RTKItemDetailsControllerPanel_SetItem

```
void RTKItemDetailsControllerPanel_SetItem( rtk_behavior self, BattlePassReward bpReward, string modelRoot = " ", string modelName = " ", bool elitePassPrompt = true )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/battlepass/rtk_item_details_controller.nut`

<a id="RTKItemDetailsModelStruct"></a>
### RTKItemDetailsModelStruct

```
struct RTKItemDetailsModelStruct
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/battlepass/rtk_item_details_controller.nut`

```
int quality
bool isOwned
string qualityLabel
vector qualityColor
string title
string subTitle
string packRarityLabel
bool packDetailsVisible
string extraItemDescription
```

<a id="RTKLabelShrinkWrap_InitMetaData"></a>
### RTKLabelShrinkWrap_InitMetaData

```
void RTKLabelShrinkWrap_InitMetaData( string behaviorType, string structType )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_label_shrink_wrap.nut`

<a id="RTKLabelShrinkWrap_OnInitialize"></a>
### RTKLabelShrinkWrap_OnInitialize

```
void RTKLabelShrinkWrap_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_label_shrink_wrap.nut`

<a id="RTKLabelShrinkWrap_OnVisualChange"></a>
### RTKLabelShrinkWrap_OnVisualChange

```
void RTKLabelShrinkWrap_OnVisualChange( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_label_shrink_wrap.nut`

<a id="RTKLabelValueModel"></a>
### RTKLabelValueModel

```
struct RTKLabelValueModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/player_stats/rtk_stats_screen_controller.nut`

```
string label
string value
string combined
```

<a id="RTKLegendLoreScreen_InitMetaData"></a>
### RTKLegendLoreScreen_InitMetaData

```
void RTKLegendLoreScreen_InitMetaData( string behaviorType, string structType )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/lore/rtk_legend_lore_screen_controller.nut`

<a id="RTKLegendLoreScreen_OnDestroy"></a>
### RTKLegendLoreScreen_OnDestroy

```
void RTKLegendLoreScreen_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/lore/rtk_legend_lore_screen_controller.nut`

<a id="RTKLegendLoreScreen_OnInitialize"></a>
### RTKLegendLoreScreen_OnInitialize

```
void RTKLegendLoreScreen_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/lore/rtk_legend_lore_screen_controller.nut`

<a id="RTKLegendLoreScreen_Properties"></a>
### RTKLegendLoreScreen_Properties

```
struct RTKLegendLoreScreen_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/lore/rtk_legend_lore_screen_controller.nut`

```
rtk_behavior stopCamera
```

<a id="RTKLegendNameplateInfo"></a>
### RTKLegendNameplateInfo

```
struct RTKLegendNameplateInfo
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/gameplay_flow/rtk_legend_nameplate_info.nut`

```
string nameString
string footnoteString
string classNameString
string classFootnoteString
asset classIconImage
array< RTKLegendNameplateInfo_Perk_Description > perkDescription = []
```

<a id="RTKLegendNameplateInfo_OnDestroy"></a>
### RTKLegendNameplateInfo_OnDestroy

```
void RTKLegendNameplateInfo_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/gameplay_flow/rtk_legend_nameplate_info.nut`

<a id="RTKLegendNameplateInfo_OnInitialize"></a>
### RTKLegendNameplateInfo_OnInitialize

```
void RTKLegendNameplateInfo_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/gameplay_flow/rtk_legend_nameplate_info.nut`

<a id="RTKLegendNameplateInfo_OnVisualChange"></a>
### RTKLegendNameplateInfo_OnVisualChange

```
void RTKLegendNameplateInfo_OnVisualChange( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/gameplay_flow/rtk_legend_nameplate_info.nut`

<a id="RTKLegendNameplateInfo_Perk_Description"></a>
### RTKLegendNameplateInfo_Perk_Description

```
struct RTKLegendNameplateInfo_Perk_Description
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/gameplay_flow/rtk_legend_nameplate_info.nut`

```
string perkDescriptionString
asset perkIconImage
```

<a id="RTKLegendNameplateInfo_Properties"></a>
### RTKLegendNameplateInfo_Properties

```
struct RTKLegendNameplateInfo_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/gameplay_flow/rtk_legend_nameplate_info.nut`

```
string characterGUID
```

<a id="RTKLegendPassButtonModel"></a>
### RTKLegendPassButtonModel

```
struct RTKLegendPassButtonModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/battlepass/rtk_legendpass_controller.nut`

```
asset icon
string name
int xpCur
int xpPerLevel
int nextLevel
bool complete
```

<a id="RTKLegendPassModelStruct"></a>
### RTKLegendPassModelStruct

```
struct RTKLegendPassModelStruct
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/battlepass/rtk_legendpass_controller.nut`

```
array<RTKLegendPassButtonModel> passList
int numPassesPossible
bool enableViewLegendsStoreButton = false
```

<a id="RTKLegendSelectorControllerPanel_OnDestroy"></a>
### RTKLegendSelectorControllerPanel_OnDestroy

```
void RTKLegendSelectorControllerPanel_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/battlepass/rtk_legendpass_controller.nut`

<a id="RTKLegendSelectorControllerPanel_OnInitialize"></a>
### RTKLegendSelectorControllerPanel_OnInitialize

```
void RTKLegendSelectorControllerPanel_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/battlepass/rtk_legendpass_controller.nut`

<a id="RTKLegendSelectorControllerPanel_Properties"></a>
### RTKLegendSelectorControllerPanel_Properties

```
struct RTKLegendSelectorControllerPanel_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/battlepass/rtk_legendpass_controller.nut`

```
int passType = -1
rtk_behavior viewLegendsButton
rtk_panel listGrid
rtk_behavior viewLegendsStoreButton
```

<a id="RTKLegendUpgradeEvoShieldModel"></a>
### RTKLegendUpgradeEvoShieldModel

```
struct RTKLegendUpgradeEvoShieldModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/legend_upgrades/components/rtk_legend_upgrades_tree_controller.nut`

```
int quality = 1
int state = 2
int level = 1
bool isLocked
```

<a id="RTKLegendUpgradesArmorCore_OnDestroy"></a>
### RTKLegendUpgradesArmorCore_OnDestroy

```
void RTKLegendUpgradesArmorCore_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/legend_upgrades/components/rtk_legend_upgrades_armor_core_controller.nut`

<a id="RTKLegendUpgradesArmorCore_OnInitialize"></a>
### RTKLegendUpgradesArmorCore_OnInitialize

```
void RTKLegendUpgradesArmorCore_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/legend_upgrades/components/rtk_legend_upgrades_armor_core_controller.nut`

<a id="RTKLegendUpgradesArmorCore_OnUpdate"></a>
### RTKLegendUpgradesArmorCore_OnUpdate

```
void RTKLegendUpgradesArmorCore_OnUpdate( rtk_behavior self, float dt )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/legend_upgrades/components/rtk_legend_upgrades_armor_core_controller.nut`

<a id="RTKLegendUpgradesArmorCore_UpdateArmorCoreDataModel"></a>
### RTKLegendUpgradesArmorCore_UpdateArmorCoreDataModel

```
void RTKLegendUpgradesArmorCore_UpdateArmorCoreDataModel(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/legend_upgrades/components/rtk_legend_upgrades_armor_core_controller.nut`

<a id="RTKLegendUpgradeTree_IsInteractable"></a>
### RTKLegendUpgradeTree_IsInteractable

```
void RTKLegendUpgradeTree_IsInteractable( bool isInteractable )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/legend_upgrades/components/rtk_legend_upgrades_tree_controller.nut`

<a id="RTKLegendUpgradeTree_OnDestroy"></a>
### RTKLegendUpgradeTree_OnDestroy

```
void RTKLegendUpgradeTree_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/legend_upgrades/components/rtk_legend_upgrades_tree_controller.nut`

<a id="RTKLegendUpgradeTree_OnInitialize"></a>
### RTKLegendUpgradeTree_OnInitialize

```
void RTKLegendUpgradeTree_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/legend_upgrades/components/rtk_legend_upgrades_tree_controller.nut`

<a id="RTKLegendUpgradeTree_Properties"></a>
### RTKLegendUpgradeTree_Properties

```
struct RTKLegendUpgradeTree_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/legend_upgrades/components/rtk_legend_upgrades_tree_controller.nut`

```
string characterGUID
rtk_panel tierList
```

<a id="RTKLegendUpgradeTree_SetCharacter"></a>
### RTKLegendUpgradeTree_SetCharacter

```
void RTKLegendUpgradeTree_SetCharacter( ItemFlavor character, bool forceUpdate = false )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/legend_upgrades/components/rtk_legend_upgrades_tree_controller.nut`

<a id="RTKLegendUpgradeTree_SetCharacterByGUID"></a>
### RTKLegendUpgradeTree_SetCharacterByGUID

```
void RTKLegendUpgradeTree_SetCharacterByGUID( int characterGUID, bool forceUpdate = false )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/legend_upgrades/components/rtk_legend_upgrades_tree_controller.nut`

<a id="RTKLegendUpgradeTree_SetDescriptionVisibility"></a>
### RTKLegendUpgradeTree_SetDescriptionVisibility

```
void RTKLegendUpgradeTree_SetDescriptionVisibility( bool isVisible )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/legend_upgrades/components/rtk_legend_upgrades_tree_controller.nut`

<a id="RTKLegendUpgradeTree_SetSkillsTabVisibility"></a>
### RTKLegendUpgradeTree_SetSkillsTabVisibility

```
void RTKLegendUpgradeTree_SetSkillsTabVisibility( bool visible )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/legend_upgrades/components/rtk_legend_upgrades_tree_controller.nut`

<a id="RTKLegendUpgradeTree_SetTitleVisibility"></a>
### RTKLegendUpgradeTree_SetTitleVisibility

```
void RTKLegendUpgradeTree_SetTitleVisibility( bool isVisible )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/legend_upgrades/components/rtk_legend_upgrades_tree_controller.nut`

<a id="RTKLegendUpgradeTree_SetUpgradeTabVisibility"></a>
### RTKLegendUpgradeTree_SetUpgradeTabVisibility

```
void RTKLegendUpgradeTree_SetUpgradeTabVisibility( bool visible )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/legend_upgrades/components/rtk_legend_upgrades_tree_controller.nut`

<a id="RTKLegendUpgradeTreeTierModel"></a>
### RTKLegendUpgradeTreeTierModel

```
struct RTKLegendUpgradeTreeTierModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/legend_upgrades/components/rtk_legend_upgrades_tree_controller.nut`

```
bool isInteractable
bool hasUpgrades
bool showTitle
bool showDescription
RTKLegendUpgradeEvoShieldModel& evoShield
RTKUpgradeCoreChoiceModel& leftUpgrade
RTKUpgradeCoreChoiceModel& rightUpgrade
```

<a id="RTKLobbySquadStatus_OnInitialize"></a>
### RTKLobbySquadStatus_OnInitialize

```
void RTKLobbySquadStatus_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/lobby/rtk_lobby_squad_status.nut`

<a id="RTKLobbySquadStatus_Properties"></a>
### RTKLobbySquadStatus_Properties

```
struct RTKLobbySquadStatus_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/lobby/rtk_lobby_squad_status.nut`

```
rtk_behavior fillButtonBehavior
```

<a id="RTKLobbySquadStatusButton_OnInitialize"></a>
### RTKLobbySquadStatusButton_OnInitialize

```
void RTKLobbySquadStatusButton_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/lobby/rtk_lobby_squad_status_button.nut`

<a id="RTKLobbySquadStatusButton_Properties"></a>
### RTKLobbySquadStatusButton_Properties

```
struct RTKLobbySquadStatusButton_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/lobby/rtk_lobby_squad_status_button.nut`

```
rtk_behavior buttonBehavior
int index
bool inspect
bool focused
```

<a id="RTKLobbySquadStatusButtonModel"></a>
### RTKLobbySquadStatusButtonModel

```
struct RTKLobbySquadStatusButtonModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/lobby/rtk_lobby_squad_status_button.nut`

```
int index
bool inspect
asset image
int level
array<bool> prestigePips
bool partyLeader
bool ready
string hoverText
string rankText
string platformIconString
string tooltipHeader
string tooltipDesc
```

<a id="RTKMaintainAspectRatio_OnVisualChange"></a>
### RTKMaintainAspectRatio_OnVisualChange

```
void RTKMaintainAspectRatio_OnVisualChange( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_aspect_ratio_maintainer.nut`

<a id="RTKMaintainAspectRatio_Properties"></a>
### RTKMaintainAspectRatio_Properties

```
struct RTKMaintainAspectRatio_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/rtk_aspect_ratio_maintainer.nut`

```
float ratioWidth = 1
float ratioHeight = 1
vector offsetsLROverride
vector offsetsTBOverride
bool shrinkToFit = false
bool runOnce = true
bool useImageAssetRatio = false
bool overrideOffsets = false
```

<a id="RTKMapModeInfo_OnInitialize"></a>
### RTKMapModeInfo_OnInitialize

```
void RTKMapModeInfo_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/gameplay_flow/rtk_map_mode_info.nut`

<a id="RTKMapModeInfo_Properties"></a>
### RTKMapModeInfo_Properties

```
struct RTKMapModeInfo_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/gameplay_flow/rtk_map_mode_info.nut`

```
rtk_behavior title
rtk_behavior subtitle
```

<a id="RTKMassPackCurrencyModel"></a>
### RTKMassPackCurrencyModel

```
struct RTKMassPackCurrencyModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/mass_pack_opening/rtk_mass_pack_rewards_controller.nut`

```
int heirloomShards = 0
int craftingMaterials = 0
int premiumCurrency = 0
int creditCurrency = 0
int exoticCurrency = 0
bool showCurrencyWidget = true
```

<a id="RTKMassPackRewardsController_OnBackPressed"></a>
### RTKMassPackRewardsController_OnBackPressed

```
void RTKMassPackRewardsController_OnBackPressed( var button )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/mass_pack_opening/rtk_mass_pack_rewards_controller.nut`

<a id="RTKMassPackRewardsController_OnDestroy"></a>
### RTKMassPackRewardsController_OnDestroy

```
void RTKMassPackRewardsController_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/mass_pack_opening/rtk_mass_pack_rewards_controller.nut`

<a id="RTKMassPackRewardsController_OnInitialize"></a>
### RTKMassPackRewardsController_OnInitialize

```
void RTKMassPackRewardsController_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/mass_pack_opening/rtk_mass_pack_rewards_controller.nut`

<a id="RTKMassPackRewardsController_Properties"></a>
### RTKMassPackRewardsController_Properties

```
struct RTKMassPackRewardsController_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/mass_pack_opening/rtk_mass_pack_rewards_controller.nut`

```
rtk_behavior itemsListBinder
rtk_behavior filtersListBinder
rtk_behavior filtersSelectableContainer
rtk_behavior allFilterButton
```

<a id="RTKMassPackRewardsFilterModel"></a>
### RTKMassPackRewardsFilterModel

```
struct RTKMassPackRewardsFilterModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/mass_pack_opening/rtk_mass_pack_rewards_controller.nut`

```
asset image = $""
int quantity = 1
bool isBrowsable = true
string name = ""
```

<a id="RTKMassPackRewardsModel"></a>
### RTKMassPackRewardsModel

```
struct RTKMassPackRewardsModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/mass_pack_opening/rtk_mass_pack_rewards_controller.nut`

```
array<RTKBrowseLootPoolItem> itemList
RTKIndividualItemInfo& individualItemInfo
RTKMassPackCurrencyModel& currencyWidgetInfo
bool isRewardSummary = false
string title
array<RTKMassPackRewardsFilterModel> availableFilters = []
```

<a id="RTKMeleeAddonsModel"></a>
### RTKMeleeAddonsModel

```
struct RTKMeleeAddonsModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/armory/components/rtk_armory_melee_addons.nut`

```
array<RTKMeleeCustomizationItemModel> addons
bool showAddonLink
```

<a id="RTKMeleeCustomizationItemModel"></a>
### RTKMeleeCustomizationItemModel

```
struct RTKMeleeCustomizationItemModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/melee/rtk_melee_customization_screen_controller.nut`

```
SettingsAssetGUID guid
string name
string description
int setTheme
int type
int state
asset icon
bool equipped
bool locked
bool selected
vector mainColor
vector secondaryColor
bool isEmpty
bool isVisible
```

<a id="RTKMeleeCustomizationModel"></a>
### RTKMeleeCustomizationModel

```
struct RTKMeleeCustomizationModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/melee/rtk_melee_customization_screen_controller.nut`

```
int selectedTab
RTKMeleeCustomizationVideoModel& video
array<RTKMeleeCustomizationSetModel> sets
RTKMeleeCustomizationSetModel& equippedItems
array<asset> equippedToLegendIcons
int heirloomShards
```

<a id="RTKMeleeCustomizationScreen_OnDestroy"></a>
### RTKMeleeCustomizationScreen_OnDestroy

```
void RTKMeleeCustomizationScreen_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/melee/rtk_melee_customization_screen_controller.nut`

<a id="RTKMeleeCustomizationScreen_OnInitialize"></a>
### RTKMeleeCustomizationScreen_OnInitialize

```
void RTKMeleeCustomizationScreen_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/melee/rtk_melee_customization_screen_controller.nut`

<a id="RTKMeleeCustomizationScreen_Properties"></a>
### RTKMeleeCustomizationScreen_Properties

```
struct RTKMeleeCustomizationScreen_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/melee/rtk_melee_customization_screen_controller.nut`

```
rtk_behavior actionButton
rtk_panel sets
```

<a id="RTKMeleeCustomizationSetModel"></a>
### RTKMeleeCustomizationSetModel

```
struct RTKMeleeCustomizationSetModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/melee/rtk_melee_customization_screen_controller.nut`

```
string title
int setTheme
RTKMeleeCustomizationItemModel& blade
RTKMeleeCustomizationItemModel& theme
RTKMeleeCustomizationItemModel& powerSource
RTKMeleeCustomizationItemModel& activationEmote
RTKMeleeCustomizationItemModel& deathbox
```

<a id="RTKMeleeCustomizationVideoModel"></a>
### RTKMeleeCustomizationVideoModel

```
struct RTKMeleeCustomizationVideoModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/melee/rtk_melee_customization_screen_controller.nut`

```
string title
string description
string assetPath
```

<a id="RTKMilestoneCarouselPanelInfo"></a>
### RTKMilestoneCarouselPanelInfo

```
struct RTKMilestoneCarouselPanelInfo
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/events/milestone/rtk_milestone_event_panel_controller.nut`

```
string name
string itemTypeDescription
int quality
bool isOwned
bool isRestricted
asset packIcon
asset coinIcon
string packName
int price
float eventOverviewPanelAlpha
float itemViewerPanelAlpha
```

<a id="RTKMilestoneCollectedCategoryInfo"></a>
### RTKMilestoneCollectedCategoryInfo

```
struct RTKMilestoneCollectedCategoryInfo
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/events/milestone/rtk_milestone_event_panel_controller.nut`

```
int quality
int quantity
int maxQuantity
```

<a id="RTKMilestoneCollectedItemInfo"></a>
### RTKMilestoneCollectedItemInfo

```
struct RTKMilestoneCollectedItemInfo
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/events/milestone/rtk_milestone_event_panel_controller.nut`

```
int quality
int state
bool isOwned
bool isPurchasable
bool isChaseItem
bool isStackable
bool hasShimmer
int gridRowSpan
int gridColSpan
int quantity
asset icon
int price
RTKMilestoneCollectedItemInfoTooltip& tooltipInfo
SettingsAssetGUID itemGuid
```

<a id="RTKMilestoneCollectedItemInfoTooltip"></a>
### RTKMilestoneCollectedItemInfoTooltip

```
struct RTKMilestoneCollectedItemInfoTooltip
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/events/milestone/rtk_milestone_event_panel_controller.nut`

```
string titleText
string descText
```

<a id="RTKMilestoneDrawerModel"></a>
### RTKMilestoneDrawerModel

```
struct RTKMilestoneDrawerModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/events/milestone/rtk_milestone_event_panel_controller.nut`

```
bool visible
float posX
RTKMilestoneProgressTrackerTierInfo& milestoneInfo
```

<a id="RTKMilestoneEventCollectionPanelModel"></a>
### RTKMilestoneEventCollectionPanelModel

```
struct RTKMilestoneEventCollectionPanelModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/events/milestone/rtk_milestone_event_panel_controller.nut`

```
string eventDescription
string guaranteedInfo
vector color
vector titleBgColor
float fullscreenBgDarkeningOpacity
int totalItems
int collectedItems
asset collectionBoxBGImage
bool collectionBoxBlur
asset collectionBoxBlurImage
asset infoBoxBGImage
bool infoBoxBlur
asset infoBoxBlurImage
asset eventKeyArt
bool isRestricted
```

<a id="RTKMilestoneEventController_OnDestroy"></a>
### RTKMilestoneEventController_OnDestroy

```
void RTKMilestoneEventController_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/milestone/rtk_milestone_event_controller.nut`

<a id="RTKMilestoneEventController_OnInitialize"></a>
### RTKMilestoneEventController_OnInitialize

```
void RTKMilestoneEventController_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/milestone/rtk_milestone_event_controller.nut`

<a id="RTKMilestoneEventController_Properties"></a>
### RTKMilestoneEventController_Properties

```
struct RTKMilestoneEventController_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/events/milestone/rtk_milestone_event_controller.nut`

```
rtk_panel contentPanel
rtk_behavior paginationBehavior
bool isStoreEventsPanel
rtk_panel loadingSpinner
```

<a id="RTKMilestoneEventController_SetInitialEventPage"></a>
### RTKMilestoneEventController_SetInitialEventPage

```
void RTKMilestoneEventController_SetInitialEventPage( string eventId )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/milestone/rtk_milestone_event_controller.nut`

<a id="RTKMilestoneEventPackInfoPanel_OnDestroy"></a>
### RTKMilestoneEventPackInfoPanel_OnDestroy

```
void RTKMilestoneEventPackInfoPanel_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/milestone/rtk_milestone_event_pack_info_controller.nut`

<a id="RTKMilestoneEventPackInfoPanel_OnInitialize"></a>
### RTKMilestoneEventPackInfoPanel_OnInitialize

```
void RTKMilestoneEventPackInfoPanel_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/milestone/rtk_milestone_event_pack_info_controller.nut`

<a id="RTKMilestoneEventPackInfoPanel_Properties"></a>
### RTKMilestoneEventPackInfoPanel_Properties

```
struct RTKMilestoneEventPackInfoPanel_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/events/milestone/rtk_milestone_event_pack_info_controller.nut`

```
rtk_behavior cancelButton
```

<a id="RTKMilestoneEventPanelController_InitMetaData"></a>
### RTKMilestoneEventPanelController_InitMetaData

```
void RTKMilestoneEventPanelController_InitMetaData( string behaviorType, string structType )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/milestone/rtk_milestone_event_panel_controller.nut`

<a id="RTKMilestoneEventPanelController_OnDestroy"></a>
### RTKMilestoneEventPanelController_OnDestroy

```
void RTKMilestoneEventPanelController_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/milestone/rtk_milestone_event_panel_controller.nut`

<a id="RTKMilestoneEventPanelController_OnDisable"></a>
### RTKMilestoneEventPanelController_OnDisable

```
void RTKMilestoneEventPanelController_OnDisable( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/milestone/rtk_milestone_event_panel_controller.nut`

<a id="RTKMilestoneEventPanelController_OnInitialize"></a>
### RTKMilestoneEventPanelController_OnInitialize

```
void RTKMilestoneEventPanelController_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/milestone/rtk_milestone_event_panel_controller.nut`

<a id="RTKMilestoneEventPanelController_OnUpdate"></a>
### RTKMilestoneEventPanelController_OnUpdate

```
void RTKMilestoneEventPanelController_OnUpdate( rtk_behavior self, float dt )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/milestone/rtk_milestone_event_panel_controller.nut`

<a id="RTKMilestoneEventPanelController_Properties"></a>
### RTKMilestoneEventPanelController_Properties

```
struct RTKMilestoneEventPanelController_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/events/milestone/rtk_milestone_event_panel_controller.nut`

```
rtk_panel offersGrid
rtk_behavior gridPagination
rtk_behavior giftButton
rtk_behavior purchaseButton
rtk_behavior informationButton
rtk_panel progressTrackerMilestones
rtk_panel progressTrackerMilestonesDrawer
```

<a id="RTKMilestoneEventPanelController_SetMilestoneEvent"></a>
### RTKMilestoneEventPanelController_SetMilestoneEvent

```
void RTKMilestoneEventPanelController_SetMilestoneEvent( rtk_behavior self, ItemFlavor event )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/milestone/rtk_milestone_event_panel_controller.nut`

<a id="RTKMilestoneEventPanelModel"></a>
### RTKMilestoneEventPanelModel

```
struct RTKMilestoneEventPanelModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/events/milestone/rtk_milestone_event_panel_controller.nut`

```
vector titleColor
vector titleBgColor
vector subtitleColor
vector disclaimerBoxColor
string completionPercentage
string nextMilestoneText
int totalItems
int currentCollectedItems
int endtime
bool isRestricted
asset trackerBoxBGImage
bool trackerBoxBlurBg
asset trackerBoxBlurImage
vector trackerProgressBarColor
vector trackerProgressBarBGColor
bool eventShopHasMilestonePack
bool hasGuaranteedPack
string guaranteedInfo
bool isWishlistEnabled
```

<a id="RTKMilestoneGiftButtonData"></a>
### RTKMilestoneGiftButtonData

```
struct RTKMilestoneGiftButtonData
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/events/milestone/rtk_milestone_event_panel_controller.nut`

```
int state = 0
```

<a id="RTKMilestonePackInfoModel"></a>
### RTKMilestonePackInfoModel

```
struct RTKMilestonePackInfoModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/events/milestone/rtk_milestone_event_pack_info_controller.nut`

```
string title
string guaranteedInfo
RTKPurchasePackRateSectionInfo& eventItemsSection
RTKPurchasePackRateSectionInfo& standardItemsSection
RTKPurchasePackRateSectionInfo& multiItemsSection
RTKPurchasePackPriceSectionInfo& priceSection
array<RTKPurchasePackInformationLines> infoLines
```

<a id="RTKMilestonePackPricingModel"></a>
### RTKMilestonePackPricingModel

```
struct RTKMilestonePackPricingModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/events/milestone/rtk_milestone_event_panel_controller.nut`

```
int discount
string originalPrice
int quantity
string price
bool isPaidPack = true
bool doesOfferExist = false
```

<a id="RTKMilestoneProgressTrackerTierInfo"></a>
### RTKMilestoneProgressTrackerTierInfo

```
struct RTKMilestoneProgressTrackerTierInfo
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/events/milestone/rtk_milestone_event_panel_controller.nut`

```
int grantLevel
int tierStartLevel
int totalCollectedItems
int currentLevel
array<RTKMilestoneCollectedItemInfo> items
int prefabIndex
int amountOfRewards
```

<a id="RTKMilestonePurchaseButtonData"></a>
### RTKMilestonePurchaseButtonData

```
struct RTKMilestonePurchaseButtonData
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/events/milestone/rtk_milestone_event_panel_controller.nut`

```
int state = 0
```

<a id="RTKMilestoneTitleInfo"></a>
### RTKMilestoneTitleInfo

```
struct RTKMilestoneTitleInfo
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/events/milestone/rtk_milestone_event_panel_controller.nut`

```
string headerText
string subheaderText
asset eventIcon
int endTime
bool bgBlur
asset bgBlurImage
float bgDarkening
asset bgImage
vector headerTextColor
vector subheaderTextColor
vector timeRemainingColor
```

<a id="RTKMinMaxDimensions_OnVisualChange"></a>
### RTKMinMaxDimensions_OnVisualChange

```
void RTKMinMaxDimensions_OnVisualChange( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_minmax_dimensions.nut`

<a id="RTKMinMaxDimensions_Properties"></a>
### RTKMinMaxDimensions_Properties

```
struct RTKMinMaxDimensions_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/rtk_minmax_dimensions.nut`

```
float minWidth = 0
float minHeight = 0
float maxWidth = FLT_MAX
float maxHeight = FLT_MAX
bool runOnce = true
```

<a id="RTKMultiItemSelector_AddOnAdditionListener"></a>
### RTKMultiItemSelector_AddOnAdditionListener

```
int RTKMultiItemSelector_AddOnAdditionListener( rtk_behavior self, void functionref() handler )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_multi_item_selector.nut`

<a id="RTKMultiItemSelector_AddOnSubtractionListener"></a>
### RTKMultiItemSelector_AddOnSubtractionListener

```
int RTKMultiItemSelector_AddOnSubtractionListener( rtk_behavior self, void functionref() handler )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_multi_item_selector.nut`

<a id="RTKMultiItemSelector_OnInitialize"></a>
### RTKMultiItemSelector_OnInitialize

```
void RTKMultiItemSelector_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_multi_item_selector.nut`

<a id="RTKMultiItemSelector_Properties"></a>
### RTKMultiItemSelector_Properties

```
struct RTKMultiItemSelector_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/rtk_multi_item_selector.nut`

```
rtk_behavior subtractionButton
rtk_behavior additionButton
void functionref( ) onSubtraction = null
void functionref( ) onAddition = null
```

<a id="RTKMutator_Abs"></a>
### RTKMutator_Abs

```
float RTKMutator_Abs( float input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_numerical_mutators.nut`

<a id="RTKMutator_AbsInt"></a>
### RTKMutator_AbsInt

```
int RTKMutator_AbsInt( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_numerical_mutators.nut`

<a id="RTKMutator_Add"></a>
### RTKMutator_Add

```
float RTKMutator_Add( float input, float x )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_numerical_mutators.nut`

<a id="RTKMutator_AddVectors"></a>
### RTKMutator_AddVectors

```
vector RTKMutator_AddVectors( vector input, vector x )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_numerical_mutators.nut`

<a id="RTKMutator_AgreeToRulesText"></a>
### RTKMutator_AgreeToRulesText

```
string RTKMutator_AgreeToRulesText( int tokenCount, int price )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/rtk_event_shop_sweepstakes_flow.nut`

<a id="RTKMutator_AlphaFromShopItemState"></a>
### RTKMutator_AlphaFromShopItemState

```
float RTKMutator_AlphaFromShopItemState( int input, float minAlpha, float maxAlpha )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/rtk_event_shop_controller.nut`

<a id="RTKMutator_AlphaFromUpgradeState"></a>
### RTKMutator_AlphaFromUpgradeState

```
float RTKMutator_AlphaFromUpgradeState( int input, float minAlpha, float maxAlpha )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/legend_upgrades/components/rtk_legend_upgrades_tree_controller.nut`

<a id="RTKMutator_And"></a>
### RTKMutator_And

```
bool RTKMutator_And( bool input, bool arg1 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_logic_mutators.nut`

<a id="RTKMutator_And2"></a>
### RTKMutator_And2

```
bool RTKMutator_And2( bool input, bool arg1, bool arg2 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_logic_mutators.nut`

<a id="RTKMutator_AndIsRTL"></a>
### RTKMutator_AndIsRTL

```
bool RTKMutator_AndIsRTL( bool input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_logic_mutators.nut`

<a id="RTKMutator_AndNot"></a>
### RTKMutator_AndNot

```
bool RTKMutator_AndNot( bool input, bool arg1 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_logic_mutators.nut`

<a id="RTKMutator_AndNot2"></a>
### RTKMutator_AndNot2

```
bool RTKMutator_AndNot2( bool input, bool arg1, bool arg2 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_logic_mutators.nut`

<a id="RTKMutator_ApexCupContainerIsBestTen"></a>
### RTKMutator_ApexCupContainerIsBestTen

```
bool RTKMutator_ApexCupContainerIsBestTen( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/rtk_apex_cup_mutators.nut`

<a id="RTKMutator_ApexCupCurrentTierIcon"></a>
### RTKMutator_ApexCupCurrentTierIcon

```
asset RTKMutator_ApexCupCurrentTierIcon( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/rtk_apex_cup_mutators.nut`

<a id="RTKMutator_ApexCupCurrentTierText"></a>
### RTKMutator_ApexCupCurrentTierText

```
string RTKMutator_ApexCupCurrentTierText( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/rtk_apex_cup_mutators.nut`

<a id="RTKMutator_ApexCupGetTierText"></a>
### RTKMutator_ApexCupGetTierText

```
string RTKMutator_ApexCupGetTierText( int tier )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/rtk_apex_cup_menu.nut`

<a id="RTKMutator_ApexCupLockStateText"></a>
### RTKMutator_ApexCupLockStateText

```
string RTKMutator_ApexCupLockStateText( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/rtk_apex_cup_mutators.nut`

<a id="RTKMutator_ApexCupNextTierIcon"></a>
### RTKMutator_ApexCupNextTierIcon

```
asset RTKMutator_ApexCupNextTierIcon( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/rtk_apex_cup_mutators.nut`

<a id="RTKMutator_ApexCupNextTierText"></a>
### RTKMutator_ApexCupNextTierText

```
string RTKMutator_ApexCupNextTierText( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/rtk_apex_cup_mutators.nut`

<a id="RTKMutator_ApexCupTierIcon"></a>
### RTKMutator_ApexCupTierIcon

```
asset RTKMutator_ApexCupTierIcon( SettingsAssetGUID input, int teirIndex )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/rtk_apex_cup_mutators.nut`

<a id="RTKMutator_ApexCupTierText"></a>
### RTKMutator_ApexCupTierText

```
string RTKMutator_ApexCupTierText( int input, int p0 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/rtk_apex_cup_mutators.nut`

<a id="RTKMutator_ApexCupTimelineSpacing"></a>
### RTKMutator_ApexCupTimelineSpacing

```
int RTKMutator_ApexCupTimelineSpacing( int timelineWidth, int buttonWidth, int numButtons )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/tabs/rtk_apex_cup_history.nut`

<a id="RTKMutator_BadgeRuiAsset"></a>
### RTKMutator_BadgeRuiAsset

```
asset RTKMutator_BadgeRuiAsset( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_asset_mutators.nut`

<a id="RTKMutator_BattlepassItemHeight"></a>
### RTKMutator_BattlepassItemHeight

```
int RTKMutator_BattlepassItemHeight( int itemDisplayType )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_controller.nut`

<a id="RTKMutator_BattlepassItemWidth"></a>
### RTKMutator_BattlepassItemWidth

```
int RTKMutator_BattlepassItemWidth( int itemDisplayType )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/battlepass/rtk_battlepass_controller.nut`

<a id="RTKMutator_CalEventFinished"></a>
### RTKMutator_CalEventFinished

```
bool RTKMutator_CalEventFinished( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_cal_event_mutators.nut`

<a id="RTKMutator_CalEventFinishTime"></a>
### RTKMutator_CalEventFinishTime

```
int RTKMutator_CalEventFinishTime( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_cal_event_mutators.nut`

<a id="RTKMutator_CalEventNextTime"></a>
### RTKMutator_CalEventNextTime

```
int RTKMutator_CalEventNextTime( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_cal_event_mutators.nut`

<a id="RTKMutator_CalEventStarted"></a>
### RTKMutator_CalEventStarted

```
bool RTKMutator_CalEventStarted( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_cal_event_mutators.nut`

<a id="RTKMutator_CalEventStartTime"></a>
### RTKMutator_CalEventStartTime

```
int RTKMutator_CalEventStartTime( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_cal_event_mutators.nut`

<a id="RTKMutator_CanRerollChallenge"></a>
### RTKMutator_CanRerollChallenge

```
bool RTKMutator_CanRerollChallenge( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_components.nut`

<a id="RTKMutator_CanToggleFavoriteChallenge"></a>
### RTKMutator_CanToggleFavoriteChallenge

```
bool RTKMutator_CanToggleFavoriteChallenge( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_components.nut`

<a id="RTKMutator_CelestialOutline"></a>
### RTKMutator_CelestialOutline

```
vector RTKMutator_CelestialOutline( int state, int theme, rtk_array defaultColors, rtk_array celestialColors )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/melee/rtk_melee_customization_screen_controller.nut`

<a id="RTKMutator_ChallengeIsCurrentBlockIndex"></a>
### RTKMutator_ChallengeIsCurrentBlockIndex

```
bool RTKMutator_ChallengeIsCurrentBlockIndex( int input, string pathToModel )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/challenges/rtk_challenges_components.nut`

<a id="RTKMutator_CheckIfWeaponMasteryEnabled"></a>
### RTKMutator_CheckIfWeaponMasteryEnabled

```
bool RTKMutator_CheckIfWeaponMasteryEnabled( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/categories/rtk_armory_categories_controller.nut`

<a id="RTKMutator_Clamp"></a>
### RTKMutator_Clamp

```
float RTKMutator_Clamp( float input, float a, float b )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_numerical_mutators.nut`

<a id="RTKMutator_Clamp01"></a>
### RTKMutator_Clamp01

```
float RTKMutator_Clamp01( float input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_numerical_mutators.nut`

<a id="RTKMutator_ClampVector"></a>
### RTKMutator_ClampVector

```
vector RTKMutator_ClampVector( vector input, vector a, vector b )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_numerical_mutators.nut`

<a id="RTKMutator_CompareStrings"></a>
### RTKMutator_CompareStrings

```
bool RTKMutator_CompareStrings( string option0, string option1 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_logic_mutators.nut`

<a id="RTKMutator_ConfirmEntryText"></a>
### RTKMutator_ConfirmEntryText

```
string RTKMutator_ConfirmEntryText( int tokenCount )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/rtk_event_shop_sweepstakes_flow.nut`

<a id="RTKMutator_ContainsInt"></a>
### RTKMutator_ContainsInt

```
bool RTKMutator_ContainsInt( int input, rtk_array p0 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_array_mutators.nut`

<a id="RTKMutator_Divide"></a>
### RTKMutator_Divide

```
float RTKMutator_Divide( float input, float x )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_numerical_mutators.nut`

<a id="RTKMutator_Equal"></a>
### RTKMutator_Equal

```
bool RTKMutator_Equal( float input, float other )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_logic_mutators.nut`

<a id="RTKMutator_FloatToInt"></a>
### RTKMutator_FloatToInt

```
int RTKMutator_FloatToInt( float input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_numerical_mutators.nut`

<a id="RTKMutator_FormatAndLocalizeNumber"></a>
### RTKMutator_FormatAndLocalizeNumber

```
string RTKMutator_FormatAndLocalizeNumber( float input, string format, bool addThousandsSeparator )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_text_mutators.nut`

<a id="RTKMutator_FormatFloat"></a>
### RTKMutator_FormatFloat

```
string RTKMutator_FormatFloat( float input, string formatString )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_text_mutators.nut`

<a id="RTKMutator_FormatFloatToPercentage"></a>
### RTKMutator_FormatFloatToPercentage

```
string RTKMutator_FormatFloatToPercentage( float input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/squad/rtk_squad_controller.nut`

<a id="RTKMutator_FormatNumberFloat"></a>
### RTKMutator_FormatNumberFloat

```
string RTKMutator_FormatNumberFloat( float input, int maxIntegers = 3, int maxDecimals = 0 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_text_mutators.nut`

<a id="RTKMutator_FormatNumberInt"></a>
### RTKMutator_FormatNumberInt

```
string RTKMutator_FormatNumberInt( int input, int maxIntegers = 3, int maxDecimals = 0 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_text_mutators.nut`

<a id="RTKMutator_FormatString"></a>
### RTKMutator_FormatString

```
string RTKMutator_FormatString( string input, string formatString )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_text_mutators.nut`

<a id="RTKMutator_FormatTimeLong"></a>
### RTKMutator_FormatTimeLong

```
string RTKMutator_FormatTimeLong( float input1 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_text_mutators.nut`

<a id="RTKMutator_FormatTimeLongTrunc"></a>
### RTKMutator_FormatTimeLongTrunc

```
string RTKMutator_FormatTimeLongTrunc( float input1 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_text_mutators.nut`

<a id="RTKMutator_FormatTimeProperty"></a>
### RTKMutator_FormatTimeProperty

```
string RTKMutator_FormatTimeProperty( float input1 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_text_mutators.nut`

<a id="RTKMutator_FormatVector"></a>
### RTKMutator_FormatVector

```
string RTKMutator_FormatVector( vector input, string formatString )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_text_mutators.nut`

<a id="RTKMutator_GamemodeIcon"></a>
### RTKMutator_GamemodeIcon

```
asset RTKMutator_GamemodeIcon( string input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_gamemode_mutators.nut`

<a id="RTKMutator_GamemodeName"></a>
### RTKMutator_GamemodeName

```
string RTKMutator_GamemodeName( string input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_gamemode_mutators.nut`

<a id="RTKMutator_GetAmmoDescription"></a>
### RTKMutator_GetAmmoDescription

```
string RTKMutator_GetAmmoDescription( int ammoType, bool isCrateWeapon )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_asset_mutators.nut`

<a id="RTKMutator_GetAmmoIcon"></a>
### RTKMutator_GetAmmoIcon

```
asset RTKMutator_GetAmmoIcon( int ammoType, bool isCrateWeapon )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_asset_mutators.nut`

<a id="RTKMutator_GetAmmoName"></a>
### RTKMutator_GetAmmoName

```
string RTKMutator_GetAmmoName( int ammoType, bool isCrateWeapon )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_asset_mutators.nut`

<a id="RTKMutator_GetArrayCount"></a>
### RTKMutator_GetArrayCount

```
int RTKMutator_GetArrayCount( rtk_array input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_logic_mutators.nut`

<a id="RTKMutator_GetArsenalsTextLocalized"></a>
### RTKMutator_GetArsenalsTextLocalized

```
string RTKMutator_GetArsenalsTextLocalized( int ammoType, bool isCrateWeapon )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/mastery/weapons/rtk_weapon_mastery_screen_controller.nut`

<a id="RTKMutator_GetCalEventGlobalSettingAsset"></a>
### RTKMutator_GetCalEventGlobalSettingAsset

```
asset RTKMutator_GetCalEventGlobalSettingAsset( int input, string settingName )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_cal_event_mutators.nut`

<a id="RTKMutator_GetCalEventGlobalSettingBool"></a>
### RTKMutator_GetCalEventGlobalSettingBool

```
bool RTKMutator_GetCalEventGlobalSettingBool( int input, string settingName )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_cal_event_mutators.nut`

<a id="RTKMutator_GetCalEventGlobalSettingFloat"></a>
### RTKMutator_GetCalEventGlobalSettingFloat

```
float RTKMutator_GetCalEventGlobalSettingFloat( int input, string settingName )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_cal_event_mutators.nut`

<a id="RTKMutator_GetCalEventGlobalSettingString"></a>
### RTKMutator_GetCalEventGlobalSettingString

```
string RTKMutator_GetCalEventGlobalSettingString( int input, string settingName )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_cal_event_mutators.nut`

<a id="RTKMutator_GetCalEventGlobalSettingVector"></a>
### RTKMutator_GetCalEventGlobalSettingVector

```
vector RTKMutator_GetCalEventGlobalSettingVector( int input, string settingName )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_cal_event_mutators.nut`

<a id="RTKMutator_GetCount"></a>
### RTKMutator_GetCount

```
int RTKMutator_GetCount( rtk_array input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_array_mutators.nut`

<a id="RTKMutator_GetEventGiftingButtonDescription"></a>
### RTKMutator_GetEventGiftingButtonDescription

```
string RTKMutator_GetEventGiftingButtonDescription( int state )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/rtk_events_panel_controller.nut`

<a id="RTKMutator_GetEventGiftingButtonTitle"></a>
### RTKMutator_GetEventGiftingButtonTitle

```
string RTKMutator_GetEventGiftingButtonTitle( int state )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/rtk_events_panel_controller.nut`

<a id="RTKMutator_GetEventPackPurchaseButtonTitle"></a>
### RTKMutator_GetEventPackPurchaseButtonTitle

```
string RTKMutator_GetEventPackPurchaseButtonTitle( int state )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/rtk_events_panel_controller.nut`

<a id="RTKMutator_GetFirstInt"></a>
### RTKMutator_GetFirstInt

```
int RTKMutator_GetFirstInt( rtk_array input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_array_mutators.nut`

<a id="RTKMutator_GetGradientAssetFromGridItemType"></a>
### RTKMutator_GetGradientAssetFromGridItemType

```
asset RTKMutator_GetGradientAssetFromGridItemType( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/store/rtk_store_item_shop.nut`

<a id="RTKMutator_GetIntAt"></a>
### RTKMutator_GetIntAt

```
int RTKMutator_GetIntAt( rtk_array input, int p0 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_array_mutators.nut`

<a id="RTKMutator_GetLastInt"></a>
### RTKMutator_GetLastInt

```
int RTKMutator_GetLastInt( rtk_array input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_array_mutators.nut`

<a id="RTKMutator_GetLoadAssetFromGridItemType"></a>
### RTKMutator_GetLoadAssetFromGridItemType

```
asset RTKMutator_GetLoadAssetFromGridItemType( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/store/rtk_store_item_shop.nut`

<a id="RTKMutator_GetPurchaseDialogButtonTitle"></a>
### RTKMutator_GetPurchaseDialogButtonTitle

```
string RTKMutator_GetPurchaseDialogButtonTitle( int state, bool isGift = false )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/dialogs/rtk_purchase_pack_selection_controller.nut`

<a id="RTKMutator_GetPurchaseDialogCancelButtonTitle"></a>
### RTKMutator_GetPurchaseDialogCancelButtonTitle

```
string RTKMutator_GetPurchaseDialogCancelButtonTitle( int state )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/dialogs/rtk_purchase_retro_pack_selection_controller.nut`

<a id="RTKMutator_GetRightIconAssetFromState"></a>
### RTKMutator_GetRightIconAssetFromState

```
asset RTKMutator_GetRightIconAssetFromState( int state )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKMutator_GetRightIconColorFromState"></a>
### RTKMutator_GetRightIconColorFromState

```
vector RTKMutator_GetRightIconColorFromState( int state )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKMutator_GetStateLocStringWishlistWidget"></a>
### RTKMutator_GetStateLocStringWishlistWidget

```
string RTKMutator_GetStateLocStringWishlistWidget( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/wishlist/rtk_wishlist_widget_controller.nut`

<a id="RTKMutator_GetStateStringColorWishlistWidget"></a>
### RTKMutator_GetStateStringColorWishlistWidget

```
vector RTKMutator_GetStateStringColorWishlistWidget( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/wishlist/rtk_wishlist_widget_controller.nut`

<a id="RTKMutator_GetWeaponLocationIcon"></a>
### RTKMutator_GetWeaponLocationIcon

```
string RTKMutator_GetWeaponLocationIcon( int ammoType, bool isCrateWeapon )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/mastery/weapons/rtk_weapon_mastery_screen_controller.nut`

<a id="RTKMutator_GMS_SquadSizeColor"></a>
### RTKMutator_GMS_SquadSizeColor

```
vector RTKMutator_GMS_SquadSizeColor( int state, int endTime, int partySize, int queueSize, int slot )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_mode_select/rtk_game_mode_select_controller.nut`

<a id="RTKMutator_GMS_SquadSizeIcon"></a>
### RTKMutator_GMS_SquadSizeIcon

```
asset RTKMutator_GMS_SquadSizeIcon( int state, int squadSize, int partySize, int queueSize, int slot )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_mode_select/rtk_game_mode_select_controller.nut`

<a id="RTKMutator_GMS_SwapImageByHeight"></a>
### RTKMutator_GMS_SwapImageByHeight

```
asset RTKMutator_GMS_SwapImageByHeight( float height, asset tile1h, asset tile2h, asset tile3h )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_mode_select/rtk_game_mode_select_controller.nut`

<a id="RTKMutator_GreaterThan"></a>
### RTKMutator_GreaterThan

```
bool RTKMutator_GreaterThan( float input, float other )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_logic_mutators.nut`

<a id="RTKMutator_GreaterThanOrEqual"></a>
### RTKMutator_GreaterThanOrEqual

```
bool RTKMutator_GreaterThanOrEqual( float input, float other )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_logic_mutators.nut`

<a id="RTKMutator_HasAny"></a>
### RTKMutator_HasAny

```
bool RTKMutator_HasAny( rtk_array input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_array_mutators.nut`

<a id="RTKMutator_HasNxProfile"></a>
### RTKMutator_HasNxProfile

```
bool RTKMutator_HasNxProfile( rtk_array profiles )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/cross_progression/rtk_cross_progression.nut`

<a id="RTKMutator_HasProperty"></a>
### RTKMutator_HasProperty

```
bool RTKMutator_HasProperty( rtk_struct input, string p0 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_struct_mutators.nut`

<a id="RTKMutator_HasStarted"></a>
### RTKMutator_HasStarted

```
bool RTKMutator_HasStarted( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_misc_mutators.nut`

<a id="RTKMutator_HideEmptyActivationEmote"></a>
### RTKMutator_HideEmptyActivationEmote

```
bool RTKMutator_HideEmptyActivationEmote( bool isVisible, bool isEmpty, int type )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/melee/rtk_melee_customization_screen_controller.nut`

<a id="RTKMutator_HideIfNotSelected"></a>
### RTKMutator_HideIfNotSelected

```
bool RTKMutator_HideIfNotSelected( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/legend_upgrades/components/rtk_legend_upgrades_tree_controller.nut`

<a id="RTKMutator_HUDQualityColor"></a>
### RTKMutator_HUDQualityColor

```
vector RTKMutator_HUDQualityColor( int input, bool exception )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_misc_mutators.nut`

<a id="RTKMutator_IfEmpty"></a>
### RTKMutator_IfEmpty

```
string RTKMutator_IfEmpty( string input, string p0 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_text_mutators.nut`

<a id="RTKMutator_IfFalseSwapColour"></a>
### RTKMutator_IfFalseSwapColour

```
vector RTKMutator_IfFalseSwapColour( vector input, bool shouldSwap, vector newColour )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_logic_mutators.nut`

<a id="RTKMutator_IfFalseSwapString"></a>
### RTKMutator_IfFalseSwapString

```
string RTKMutator_IfFalseSwapString( string input, bool shouldSwap, string newString )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_logic_mutators.nut`

<a id="RTKMutator_IfTrueSwapColour"></a>
### RTKMutator_IfTrueSwapColour

```
vector RTKMutator_IfTrueSwapColour( vector input, bool shouldSwap, vector newColour )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_logic_mutators.nut`

<a id="RTKMutator_IfTrueSwapString"></a>
### RTKMutator_IfTrueSwapString

```
string RTKMutator_IfTrueSwapString( string input, bool shouldSwap, string newString )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_logic_mutators.nut`

<a id="RTKMutator_InboxMessageAreaHeight"></a>
### RTKMutator_InboxMessageAreaHeight

```
int RTKMutator_InboxMessageAreaHeight( int itemsCount, string deeplink )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/inbox/rtk_inbox_controller.nut`

<a id="RTKMutator_InRangeExclusive"></a>
### RTKMutator_InRangeExclusive

```
bool RTKMutator_InRangeExclusive( float input, float lowerBound, float upperBound )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_logic_mutators.nut`

<a id="RTKMutator_InRangeInclusive"></a>
### RTKMutator_InRangeInclusive

```
bool RTKMutator_InRangeInclusive( float input, float lowerBound, float upperBound )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_logic_mutators.nut`

<a id="RTKMutator_IntEqual"></a>
### RTKMutator_IntEqual

```
bool RTKMutator_IntEqual( int input, int other )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_logic_mutators.nut`

<a id="RTKMutator_IntNotEqual"></a>
### RTKMutator_IntNotEqual

```
bool RTKMutator_IntNotEqual( int input, int other )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_logic_mutators.nut`

<a id="RTKMutator_IntToFloat"></a>
### RTKMutator_IntToFloat

```
float RTKMutator_IntToFloat( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_numerical_mutators.nut`

<a id="RTKMutator_IsArrayEmpty"></a>
### RTKMutator_IsArrayEmpty

```
bool RTKMutator_IsArrayEmpty( rtk_array input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_logic_mutators.nut`

<a id="RTKMutator_IsAssetEmpty"></a>
### RTKMutator_IsAssetEmpty

```
bool RTKMutator_IsAssetEmpty( asset input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_asset_mutators.nut`

<a id="RTKMutator_IsBeforeCurrentTime"></a>
### RTKMutator_IsBeforeCurrentTime

```
bool RTKMutator_IsBeforeCurrentTime( float targetTime, bool isAlsoAboveZero )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_misc_mutators.nut`

<a id="RTKMutator_IsCosmeticStateEquipped"></a>
### RTKMutator_IsCosmeticStateEquipped

```
bool RTKMutator_IsCosmeticStateEquipped( int state )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKMutator_IsCosmeticStateLockedOrRestricted"></a>
### RTKMutator_IsCosmeticStateLockedOrRestricted

```
bool RTKMutator_IsCosmeticStateLockedOrRestricted( int state )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKMutator_IsCosmeticStateSelected"></a>
### RTKMutator_IsCosmeticStateSelected

```
bool RTKMutator_IsCosmeticStateSelected( int state )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/armory/rtk_cosmetic_equip_controller.nut`

<a id="RTKMutator_IsEmpty"></a>
### RTKMutator_IsEmpty

```
bool RTKMutator_IsEmpty( string input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_text_mutators.nut`

<a id="RTKMutator_IsEqual"></a>
### RTKMutator_IsEqual

```
bool RTKMutator_IsEqual( string input, string p0 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_text_mutators.nut`

<a id="RTKMutator_IsEven"></a>
### RTKMutator_IsEven

```
bool RTKMutator_IsEven( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_numerical_mutators.nut`

<a id="RTKMutator_IsEventGiftingButtonInteractable"></a>
### RTKMutator_IsEventGiftingButtonInteractable

```
bool RTKMutator_IsEventGiftingButtonInteractable( int state )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/rtk_events_panel_controller.nut`

<a id="RTKMutator_IsEventGiftingButtonVisible"></a>
### RTKMutator_IsEventGiftingButtonVisible

```
bool RTKMutator_IsEventGiftingButtonVisible( int state )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/rtk_events_panel_controller.nut`

<a id="RTKMutator_IsEventPackPurchaseButtonInteractable"></a>
### RTKMutator_IsEventPackPurchaseButtonInteractable

```
bool RTKMutator_IsEventPackPurchaseButtonInteractable( int state )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/rtk_events_panel_controller.nut`

<a id="RTKMutator_IsImageHorizontal"></a>
### RTKMutator_IsImageHorizontal

```
bool RTKMutator_IsImageHorizontal( asset input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_asset_mutators.nut`

<a id="RTKMutator_IsImageSquare"></a>
### RTKMutator_IsImageSquare

```
bool RTKMutator_IsImageSquare( asset input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_asset_mutators.nut`

<a id="RTKMutator_IsImageVertical"></a>
### RTKMutator_IsImageVertical

```
bool RTKMutator_IsImageVertical( asset input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_asset_mutators.nut`

<a id="RTKMutator_IsLocalPlayer"></a>
### RTKMutator_IsLocalPlayer

```
bool RTKMutator_IsLocalPlayer( string input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_misc_mutators.nut`

<a id="RTKMutator_IsNegative"></a>
### RTKMutator_IsNegative

```
bool RTKMutator_IsNegative( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_numerical_mutators.nut`

<a id="RTKMutator_IsOdd"></a>
### RTKMutator_IsOdd

```
bool RTKMutator_IsOdd( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_numerical_mutators.nut`

<a id="RTKMutator_IsPlatformNX"></a>
### RTKMutator_IsPlatformNX

```
bool RTKMutator_IsPlatformNX( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_misc_mutators.nut`

<a id="RTKMutator_IsPurchaseButtonInteractable"></a>
### RTKMutator_IsPurchaseButtonInteractable

```
bool RTKMutator_IsPurchaseButtonInteractable( int state )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/dialogs/rtk_purchase_pack_selection_controller.nut`

<a id="RTKMutator_IsPurchaseDialogCancelButtonInteractable"></a>
### RTKMutator_IsPurchaseDialogCancelButtonInteractable

```
bool RTKMutator_IsPurchaseDialogCancelButtonInteractable( int state )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/dialogs/rtk_purchase_retro_pack_selection_controller.nut`

<a id="RTKMutator_IsTimeLessThanOneDay"></a>
### RTKMutator_IsTimeLessThanOneDay

```
bool RTKMutator_IsTimeLessThanOneDay( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_misc_mutators.nut`

<a id="RTKMutator_IsTimestampFinished"></a>
### RTKMutator_IsTimestampFinished

```
bool RTKMutator_IsTimestampFinished( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_misc_mutators.nut`

<a id="RTKMutator_IsWishlistActiveWishlistWidget"></a>
### RTKMutator_IsWishlistActiveWishlistWidget

```
bool RTKMutator_IsWishlistActiveWishlistWidget( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/wishlist/rtk_wishlist_widget_controller.nut`

<a id="RTKMutator_IsWishlistDialogRecommended"></a>
### RTKMutator_IsWishlistDialogRecommended

```
bool RTKMutator_IsWishlistDialogRecommended( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/wishlist/rtk_wishlist_dialog_controller.nut`

<a id="RTKMutator_IsWishlistFrontActive"></a>
### RTKMutator_IsWishlistFrontActive

```
bool RTKMutator_IsWishlistFrontActive( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/wishlist/rtk_wishlist_menu_controller.nut`

<a id="RTKMutator_IsWishlistFrontInactive"></a>
### RTKMutator_IsWishlistFrontInactive

```
bool RTKMutator_IsWishlistFrontInactive( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/wishlist/rtk_wishlist_menu_controller.nut`

<a id="RTKMutator_IsWishlistFrontInvalid"></a>
### RTKMutator_IsWishlistFrontInvalid

```
bool RTKMutator_IsWishlistFrontInvalid( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/wishlist/rtk_wishlist_menu_controller.nut`

<a id="RTKMutator_IsWishlistInactiveWishlistWidget"></a>
### RTKMutator_IsWishlistInactiveWishlistWidget

```
bool RTKMutator_IsWishlistInactiveWishlistWidget( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/wishlist/rtk_wishlist_widget_controller.nut`

<a id="RTKMutator_ItemFlavorAsset"></a>
### RTKMutator_ItemFlavorAsset

```
asset RTKMutator_ItemFlavorAsset( int input, string p0 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_item_mutators.nut`

<a id="RTKMutator_ItemFlavorBool"></a>
### RTKMutator_ItemFlavorBool

```
bool RTKMutator_ItemFlavorBool( int input, string p0 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_item_mutators.nut`

<a id="RTKMutator_ItemFlavorFloat"></a>
### RTKMutator_ItemFlavorFloat

```
float RTKMutator_ItemFlavorFloat( int input, string p0 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_item_mutators.nut`

<a id="RTKMutator_ItemFlavorIcon"></a>
### RTKMutator_ItemFlavorIcon

```
asset RTKMutator_ItemFlavorIcon( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_item_mutators.nut`

<a id="RTKMutator_ItemFlavorInt"></a>
### RTKMutator_ItemFlavorInt

```
int RTKMutator_ItemFlavorInt( int input, string p0 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_item_mutators.nut`

<a id="RTKMutator_ItemFlavorLongDescription"></a>
### RTKMutator_ItemFlavorLongDescription

```
string RTKMutator_ItemFlavorLongDescription( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_item_mutators.nut`

<a id="RTKMutator_ItemFlavorLongName"></a>
### RTKMutator_ItemFlavorLongName

```
string RTKMutator_ItemFlavorLongName( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_item_mutators.nut`

<a id="RTKMutator_ItemFlavorShortDescription"></a>
### RTKMutator_ItemFlavorShortDescription

```
string RTKMutator_ItemFlavorShortDescription( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_item_mutators.nut`

<a id="RTKMutator_ItemFlavorShortName"></a>
### RTKMutator_ItemFlavorShortName

```
string RTKMutator_ItemFlavorShortName( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_item_mutators.nut`

<a id="RTKMutator_ItemFlavorSourceIcon"></a>
### RTKMutator_ItemFlavorSourceIcon

```
asset RTKMutator_ItemFlavorSourceIcon( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_item_mutators.nut`

<a id="RTKMutator_ItemFlavorString"></a>
### RTKMutator_ItemFlavorString

```
string RTKMutator_ItemFlavorString( int input, string p0 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_item_mutators.nut`

<a id="RTKMutator_ItemFlavorVector"></a>
### RTKMutator_ItemFlavorVector

```
vector RTKMutator_ItemFlavorVector( int input, string p0 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_item_mutators.nut`

<a id="RTKMutator_Lerp"></a>
### RTKMutator_Lerp

```
float RTKMutator_Lerp( float input, float a, float b )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_numerical_mutators.nut`

<a id="RTKMutator_LerpVector"></a>
### RTKMutator_LerpVector

```
vector RTKMutator_LerpVector( float input, vector a, vector b )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_numerical_mutators.nut`

<a id="RTKMutator_LessThan"></a>
### RTKMutator_LessThan

```
bool RTKMutator_LessThan( float input, float other )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_logic_mutators.nut`

<a id="RTKMutator_LessThanOrEqual"></a>
### RTKMutator_LessThanOrEqual

```
bool RTKMutator_LessThanOrEqual( float input, float other )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_logic_mutators.nut`

<a id="RTKMutator_LocalizeAndShortenNumber_Float"></a>
### RTKMutator_LocalizeAndShortenNumber_Float

```
string RTKMutator_LocalizeAndShortenNumber_Float( float number, int maxDisplayIntegral, int maxDisplayDecimal, bool showMaxDisplayWhenShortened, bool showDecimalBelowMaxDisplayIntegral )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_text_mutators.nut`

<a id="RTKMutator_LocalizeAndShortenNumber_Int"></a>
### RTKMutator_LocalizeAndShortenNumber_Int

```
string RTKMutator_LocalizeAndShortenNumber_Int( int number, int maxDisplayIntegral, int maxDisplayDecimal )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_text_mutators.nut`

<a id="RTKMutator_LocalizeOrdinal"></a>
### RTKMutator_LocalizeOrdinal

```
string RTKMutator_LocalizeOrdinal( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_text_mutators.nut`

<a id="RTKMutator_LocalizePluralString"></a>
### RTKMutator_LocalizePluralString

```
string RTKMutator_LocalizePluralString( int count, string singular, string plural )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_text_mutators.nut`

<a id="RTKMutator_LocalizeString"></a>
### RTKMutator_LocalizeString

```
string RTKMutator_LocalizeString( string input1 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_text_mutators.nut`

<a id="RTKMutator_LocalizeStringInAnother"></a>
### RTKMutator_LocalizeStringInAnother

```
string RTKMutator_LocalizeStringInAnother( string input1, string input2 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_text_mutators.nut`

<a id="RTKMutator_Max"></a>
### RTKMutator_Max

```
float RTKMutator_Max( float input, float x )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_numerical_mutators.nut`

<a id="RTKMutator_Minus"></a>
### RTKMutator_Minus

```
int RTKMutator_Minus( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_numerical_mutators.nut`

<a id="RTKMutator_ModelGetString"></a>
### RTKMutator_ModelGetString

```
string RTKMutator_ModelGetString( string input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_model_mutators.nut`

<a id="RTKMutator_Modulo"></a>
### RTKMutator_Modulo

```
float RTKMutator_Modulo( float input, float x )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_numerical_mutators.nut`

<a id="RTKMutator_Multiply"></a>
### RTKMutator_Multiply

```
float RTKMutator_Multiply( float input, float x )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_numerical_mutators.nut`

<a id="RTKMutator_MultiplyByVector"></a>
### RTKMutator_MultiplyByVector

```
vector RTKMutator_MultiplyByVector( float input, vector x )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_numerical_mutators.nut`

<a id="RTKMutator_MultiplyByVectorX"></a>
### RTKMutator_MultiplyByVectorX

```
vector RTKMutator_MultiplyByVectorX( float input, vector x )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_numerical_mutators.nut`

<a id="RTKMutator_MultiplyByVectorY"></a>
### RTKMutator_MultiplyByVectorY

```
vector RTKMutator_MultiplyByVectorY( float input, vector x )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_numerical_mutators.nut`

<a id="RTKMutator_MultiplyByVectorZ"></a>
### RTKMutator_MultiplyByVectorZ

```
vector RTKMutator_MultiplyByVectorZ( float input, vector x )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_numerical_mutators.nut`

<a id="RTKMutator_Not"></a>
### RTKMutator_Not

```
bool RTKMutator_Not( bool input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_logic_mutators.nut`

<a id="RTKMutator_NotEqual"></a>
### RTKMutator_NotEqual

```
bool RTKMutator_NotEqual( float input, float other )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_logic_mutators.nut`

<a id="RTKMutator_NotForRTL"></a>
### RTKMutator_NotForRTL

```
bool RTKMutator_NotForRTL( bool input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_logic_mutators.nut`

<a id="RTKMutator_NumberTitleText"></a>
### RTKMutator_NumberTitleText

```
string RTKMutator_NumberTitleText( string titleText, int tokenCount )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/rtk_event_shop_sweepstakes_flow.nut`

<a id="RTKMutator_Or"></a>
### RTKMutator_Or

```
bool RTKMutator_Or( bool input, bool arg1 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_logic_mutators.nut`

<a id="RTKMutator_OrIsRTL"></a>
### RTKMutator_OrIsRTL

```
bool RTKMutator_OrIsRTL( bool input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_logic_mutators.nut`

<a id="RTKMutator_PanelName"></a>
### RTKMutator_PanelName

```
string RTKMutator_PanelName( rtk_panel input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_misc_mutators.nut`

<a id="RTKMutator_PickAssetFrom"></a>
### RTKMutator_PickAssetFrom

```
asset RTKMutator_PickAssetFrom( int input, rtk_array p0 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_array_mutators.nut`

<a id="RTKMutator_PickAssetFromFour"></a>
### RTKMutator_PickAssetFromFour

```
asset RTKMutator_PickAssetFromFour( int input, asset option0, asset option1, asset option2, asset option3 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_asset_mutators.nut`

<a id="RTKMutator_PickAssetFromThree"></a>
### RTKMutator_PickAssetFromThree

```
asset RTKMutator_PickAssetFromThree( int input, asset option0, asset option1, asset option2 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_asset_mutators.nut`

<a id="RTKMutator_PickAssetFromTwo"></a>
### RTKMutator_PickAssetFromTwo

```
asset RTKMutator_PickAssetFromTwo( int input, asset option0, asset option1 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_asset_mutators.nut`

<a id="RTKMutator_PickBoolFromThree"></a>
### RTKMutator_PickBoolFromThree

```
bool RTKMutator_PickBoolFromThree( int input, bool option0, bool option1, bool option2 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_logic_mutators.nut`

<a id="RTKMutator_PickBoolFromTwo"></a>
### RTKMutator_PickBoolFromTwo

```
bool RTKMutator_PickBoolFromTwo( int input, bool option0, bool option1 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_logic_mutators.nut`

<a id="RTKMutator_PickFloat2From"></a>
### RTKMutator_PickFloat2From

```
vector RTKMutator_PickFloat2From( int input, rtk_array p0 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_array_mutators.nut`

<a id="RTKMutator_PickFloat3From"></a>
### RTKMutator_PickFloat3From

```
vector RTKMutator_PickFloat3From( int input, rtk_array p0 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_array_mutators.nut`

<a id="RTKMutator_PickFloatFrom"></a>
### RTKMutator_PickFloatFrom

```
float RTKMutator_PickFloatFrom( int input, rtk_array p0 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_array_mutators.nut`

<a id="RTKMutator_PickFloatFromThree"></a>
### RTKMutator_PickFloatFromThree

```
float RTKMutator_PickFloatFromThree( int input, float param0, float param1, float param2 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_numerical_mutators.nut`

<a id="RTKMutator_PickFloatFromTwo"></a>
### RTKMutator_PickFloatFromTwo

```
float RTKMutator_PickFloatFromTwo( int input, float option0, float option1 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_numerical_mutators.nut`

<a id="RTKMutator_PickIntFrom"></a>
### RTKMutator_PickIntFrom

```
int RTKMutator_PickIntFrom( int input, rtk_array p0 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_array_mutators.nut`

<a id="RTKMutator_PickIntFromFour"></a>
### RTKMutator_PickIntFromFour

```
int RTKMutator_PickIntFromFour( int input, int option0, int option1, int option2, int option3 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_numerical_mutators.nut`

<a id="RTKMutator_PickIntFromTwo"></a>
### RTKMutator_PickIntFromTwo

```
int RTKMutator_PickIntFromTwo( int input, int option0, int option1 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_numerical_mutators.nut`

<a id="RTKMutator_PickStringFrom"></a>
### RTKMutator_PickStringFrom

```
string RTKMutator_PickStringFrom( int input, rtk_array p0 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_array_mutators.nut`

<a id="RTKMutator_PickStringFromThree"></a>
### RTKMutator_PickStringFromThree

```
string RTKMutator_PickStringFromThree( int input, string param0, string param1, string param2 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_text_mutators.nut`

<a id="RTKMutator_PickStringFromTwo"></a>
### RTKMutator_PickStringFromTwo

```
string RTKMutator_PickStringFromTwo( int input, string option0, string option1 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_text_mutators.nut`

<a id="RTKMutator_PickTooltipAction"></a>
### RTKMutator_PickTooltipAction

```
string RTKMutator_PickTooltipAction( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/legend_upgrades/components/rtk_legend_upgrades_tree_controller.nut`

<a id="RTKMutator_PickVectorFromFour"></a>
### RTKMutator_PickVectorFromFour

```
vector RTKMutator_PickVectorFromFour( int input, vector param0, vector param1, vector param2, vector param3 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_numerical_mutators.nut`

<a id="RTKMutator_PickVectorFromThree"></a>
### RTKMutator_PickVectorFromThree

```
vector RTKMutator_PickVectorFromThree( int input, vector param0, vector param1, vector param2 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_numerical_mutators.nut`

<a id="RTKMutator_PickVectorFromTwo"></a>
### RTKMutator_PickVectorFromTwo

```
vector RTKMutator_PickVectorFromTwo( int input, vector option0, vector option1 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_numerical_mutators.nut`

<a id="RTKMutator_PlatformIcon"></a>
### RTKMutator_PlatformIcon

```
asset RTKMutator_PlatformIcon( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_asset_mutators.nut`

<a id="RTKMutator_PlayerDisplayName"></a>
### RTKMutator_PlayerDisplayName

```
string RTKMutator_PlayerDisplayName( string input, string hardware )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_misc_mutators.nut`

<a id="RTKMutator_PositionXPNotch"></a>
### RTKMutator_PositionXPNotch

```
int RTKMutator_PositionXPNotch( int input, int offset, int width )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/mastery/weapons/rtk_weapon_mastery_screen_controller.nut`

<a id="RTKMutator_PostgameProgressionMasteryAmmoIcon"></a>
### RTKMutator_PostgameProgressionMasteryAmmoIcon

```
asset RTKMutator_PostgameProgressionMasteryAmmoIcon( int guid )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/post_game/progression/rtk_postgame_progression_controller.nut`

<a id="RTKMutator_PostgameProgressionMasteryWeaponIcon"></a>
### RTKMutator_PostgameProgressionMasteryWeaponIcon

```
asset RTKMutator_PostgameProgressionMasteryWeaponIcon( int guid )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/post_game/progression/rtk_postgame_progression_controller.nut`

<a id="RTKMutator_PostgameProgressionMasteryWeaponLevelText"></a>
### RTKMutator_PostgameProgressionMasteryWeaponLevelText

```
string RTKMutator_PostgameProgressionMasteryWeaponLevelText( int currentLevel, int currentLevelReqXP, int currentLevelXP )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/post_game/progression/rtk_postgame_progression_controller.nut`

<a id="RTKMutator_PostgameProgressionMasteryWeaponSubtitle"></a>
### RTKMutator_PostgameProgressionMasteryWeaponSubtitle

```
string RTKMutator_PostgameProgressionMasteryWeaponSubtitle( bool hasLeveledUp, int currentLevel )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/post_game/progression/rtk_postgame_progression_controller.nut`

<a id="RTKMutator_PreviewAreaHeaderText"></a>
### RTKMutator_PreviewAreaHeaderText

```
string RTKMutator_PreviewAreaHeaderText( int daysRemaining )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/inbox/rtk_inbox_controller.nut`

<a id="RTKMutator_QualityColor"></a>
### RTKMutator_QualityColor

```
vector RTKMutator_QualityColor( int input, bool exception )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_misc_mutators.nut`

<a id="RTKMutator_QualityName"></a>
### RTKMutator_QualityName

```
string RTKMutator_QualityName( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_misc_mutators.nut`

<a id="RTKMutator_QualityTextColor"></a>
### RTKMutator_QualityTextColor

```
vector RTKMutator_QualityTextColor( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_misc_mutators.nut`

<a id="RTKMutator_ScaleVector"></a>
### RTKMutator_ScaleVector

```
vector RTKMutator_ScaleVector( vector input, float x )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_numerical_mutators.nut`

<a id="RTKMutator_ShouldBlockWishlistGridInput"></a>
### RTKMutator_ShouldBlockWishlistGridInput

```
bool RTKMutator_ShouldBlockWishlistGridInput( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/wishlist/rtk_wishlist_menu_controller.nut`

<a id="RTKMutator_ShouldShowWishlistEdgecasePanel"></a>
### RTKMutator_ShouldShowWishlistEdgecasePanel

```
bool RTKMutator_ShouldShowWishlistEdgecasePanel( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/wishlist/rtk_wishlist_menu_controller.nut`

<a id="RTKMutator_ShouldShowWishlistFreeEdits"></a>
### RTKMutator_ShouldShowWishlistFreeEdits

```
bool RTKMutator_ShouldShowWishlistFreeEdits( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/wishlist/rtk_wishlist_menu_controller.nut`

<a id="RTKMutator_ShouldShowWishlistInnerGlow"></a>
### RTKMutator_ShouldShowWishlistInnerGlow

```
bool RTKMutator_ShouldShowWishlistInnerGlow( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/wishlist/rtk_wishlist_menu_controller.nut`

<a id="RTKMutator_ShouldShowWishlistStrongGlow"></a>
### RTKMutator_ShouldShowWishlistStrongGlow

```
bool RTKMutator_ShouldShowWishlistStrongGlow( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/wishlist/rtk_wishlist_menu_controller.nut`

<a id="RTKMutator_ShowCustomizationItem"></a>
### RTKMutator_ShowCustomizationItem

```
bool RTKMutator_ShowCustomizationItem( int currentTab, int tab, bool isVisible )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/melee/rtk_melee_customization_screen_controller.nut`

<a id="RTKMutator_ShowInboxDivider"></a>
### RTKMutator_ShowInboxDivider

```
bool RTKMutator_ShowInboxDivider( int itemsCount, string deeplink )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/inbox/rtk_inbox_controller.nut`

<a id="RTKMutator_ShowOnlyArtifactSet"></a>
### RTKMutator_ShowOnlyArtifactSet

```
bool RTKMutator_ShowOnlyArtifactSet( int currentTab, int theme )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/melee/rtk_melee_customization_screen_controller.nut`

<a id="RTKMutator_StrEqual"></a>
### RTKMutator_StrEqual

```
bool RTKMutator_StrEqual( string input, string other )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_logic_mutators.nut`

<a id="RTKMutator_StrLen"></a>
### RTKMutator_StrLen

```
int RTKMutator_StrLen( string input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_text_mutators.nut`

<a id="RTKMutator_StrNotEqual"></a>
### RTKMutator_StrNotEqual

```
bool RTKMutator_StrNotEqual( string input, string other )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_logic_mutators.nut`

<a id="RTKMutator_Subtract"></a>
### RTKMutator_Subtract

```
float RTKMutator_Subtract( float input, float x )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_numerical_mutators.nut`

<a id="RTKMutator_SubtractVectors"></a>
### RTKMutator_SubtractVectors

```
vector RTKMutator_SubtractVectors( vector input, vector x )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_numerical_mutators.nut`

<a id="RTKMutator_TierXPosition"></a>
### RTKMutator_TierXPosition

```
int RTKMutator_TierXPosition( int input, int xOffset )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/rtk_event_shop_controller.nut`

<a id="RTKMutator_TierYPosition"></a>
### RTKMutator_TierYPosition

```
int RTKMutator_TierYPosition( int input, int yOffset )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/rtk_event_shop_controller.nut`

<a id="RTKMutator_ToolTipActionTextVisible"></a>
### RTKMutator_ToolTipActionTextVisible

```
bool RTKMutator_ToolTipActionTextVisible( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/legend_upgrades/components/rtk_legend_upgrades_tree_controller.nut`

<a id="RTKMutator_ToUpper"></a>
### RTKMutator_ToUpper

```
string RTKMutator_ToUpper( string input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_text_mutators.nut`

<a id="RTKMutator_UpgradesToolTipIsActive"></a>
### RTKMutator_UpgradesToolTipIsActive

```
bool RTKMutator_UpgradesToolTipIsActive( int input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/legend_upgrades/components/rtk_legend_upgrades_tree_controller.nut`

<a id="RTKMutator_VectorEqual"></a>
### RTKMutator_VectorEqual

```
bool RTKMutator_VectorEqual( vector input, vector other )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_logic_mutators.nut`

<a id="RTKMutator_VectorMultiply"></a>
### RTKMutator_VectorMultiply

```
vector RTKMutator_VectorMultiply( vector input, float a )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_numerical_mutators.nut`

<a id="RTKMutator_VectorMultiplyVector"></a>
### RTKMutator_VectorMultiplyVector

```
vector RTKMutator_VectorMultiplyVector( vector input, vector a )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_numerical_mutators.nut`

<a id="RTKMutator_VectorNotEqual"></a>
### RTKMutator_VectorNotEqual

```
bool RTKMutator_VectorNotEqual( vector input, vector other )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_logic_mutators.nut`

<a id="RTKMutator_VectorX"></a>
### RTKMutator_VectorX

```
float RTKMutator_VectorX( vector input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_numerical_mutators.nut`

<a id="RTKMutator_VectorY"></a>
### RTKMutator_VectorY

```
float RTKMutator_VectorY( vector input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_numerical_mutators.nut`

<a id="RTKMutator_VectorZ"></a>
### RTKMutator_VectorZ

```
float RTKMutator_VectorZ( vector input )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/mutators/_rtk_numerical_mutators.nut`

<a id="RTKMythicWeaponInspectScreen_InspectOffer"></a>
### RTKMythicWeaponInspectScreen_InspectOffer

```
void RTKMythicWeaponInspectScreen_InspectOffer( GRXScriptOffer offer )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/inspect/rtk_mythic_weapon_inspect_controller.nut`

<a id="RTKMythicWeaponInspectScreen_OnDestroy"></a>
### RTKMythicWeaponInspectScreen_OnDestroy

```
void RTKMythicWeaponInspectScreen_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/inspect/rtk_mythic_weapon_inspect_controller.nut`

<a id="RTKMythicWeaponInspectScreen_OnInitialize"></a>
### RTKMythicWeaponInspectScreen_OnInitialize

```
void RTKMythicWeaponInspectScreen_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/inspect/rtk_mythic_weapon_inspect_controller.nut`

<a id="RTKMythicWeaponInspectScreen_Properties"></a>
### RTKMythicWeaponInspectScreen_Properties

```
struct RTKMythicWeaponInspectScreen_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/inspect/rtk_mythic_weapon_inspect_controller.nut`

```
rtk_behavior mythicWeaponInspectBehavior
```

<a id="RTKNewPlayerPassInfoPanel_OnInitialize"></a>
### RTKNewPlayerPassInfoPanel_OnInitialize

```
void RTKNewPlayerPassInfoPanel_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/battlepass/new_player_pass/rtk_new_player_pass_info_panel.nut`

<a id="RTKNewPlayerPassInfoPanel_Properties"></a>
### RTKNewPlayerPassInfoPanel_Properties

```
struct RTKNewPlayerPassInfoPanel_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/battlepass/new_player_pass/rtk_new_player_pass_info_panel.nut`

```
rtk_behavior viewPassButton
```

<a id="RTKNewPlayerPassInfoPanelModel"></a>
### RTKNewPlayerPassInfoPanelModel

```
struct RTKNewPlayerPassInfoPanelModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/battlepass/new_player_pass/rtk_new_player_pass_info_panel.nut`

```
string title1
string title2
string title3
string altTitle
string altTitle2
string info1
string info2
string info3
string info4
string additional1
string additional2
string backgroundPathLeft
string backgroundPathCenter
string backgroundPathRight
string buttonLabel
bool isChallenges
bool isCompleted
```

<a id="RTKOfferButton_FailedButton"></a>
### RTKOfferButton_FailedButton

```
RTKOfferButtonModel RTKOfferButton_FailedButton(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/buttons/rtk_offer_button.nut`

<a id="RTKOfferButton_OnDestroy"></a>
### RTKOfferButton_OnDestroy

```
void RTKOfferButton_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/buttons/rtk_offer_button.nut`

<a id="RTKOfferButton_OnInitialize"></a>
### RTKOfferButton_OnInitialize

```
void RTKOfferButton_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/buttons/rtk_offer_button.nut`

<a id="RTKOfferButton_Properties"></a>
### RTKOfferButton_Properties

```
struct RTKOfferButton_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/buttons/rtk_offer_button.nut`

```
int slotIndex
int offerIndex
rtk_behavior buttonBehavior
rtk_panel purchaseLimitParent
```

<a id="RTKOfferButton_RemoveEventListener"></a>
### RTKOfferButton_RemoveEventListener

```
void RTKOfferButton_RemoveEventListener( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/buttons/rtk_offer_button.nut`

<a id="RTKOfferButton_TryTraceStoreButtonAssetDownloadRequired"></a>
### RTKOfferButton_TryTraceStoreButtonAssetDownloadRequired

```
void RTKOfferButton_TryTraceStoreButtonAssetDownloadRequired( GRXScriptOffer offer, RTKOfferButtonModel offerButtonModel )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/buttons/rtk_offer_button.nut`

<a id="RTKOfferButtonModel"></a>
### RTKOfferButtonModel

```
struct RTKOfferButtonModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/buttons/rtk_offer_button.nut`

```
int offerIndex
asset offerImage
bool newPriceShow
int rarity
string newPrice
string offerName
string offerType
string price
string discount
string purchaseLimit
string imageRef
asset binkRef
int pakType
asset sourceIcon
asset legendIcon
asset finishIcon
asset trailIcon
array<RTKAutoCrossfaderImageModel> crossfaderImages
vector priceColor
vector newPriceColor
bool isOnlyGiftable
bool locked
string setItemLevel
bool isBaseItem
bool isAddOn
int setItemIndex
```

<a id="RTKOfferRestrictionInfo_OnInitialize"></a>
### RTKOfferRestrictionInfo_OnInitialize

```
void RTKOfferRestrictionInfo_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_offer_restriction_info.nut`

<a id="RTKOfferRestrictionInfo_Properties"></a>
### RTKOfferRestrictionInfo_Properties

```
struct RTKOfferRestrictionInfo_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/rtk_offer_restriction_info.nut`

```
bool isRestricted
```

<a id="RTKOfferSetButton_OnDestroy"></a>
### RTKOfferSetButton_OnDestroy

```
void RTKOfferSetButton_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/buttons/rtk_offer_set_button.nut`

<a id="RTKOfferSetButton_OnInitialize"></a>
### RTKOfferSetButton_OnInitialize

```
void RTKOfferSetButton_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/buttons/rtk_offer_set_button.nut`

<a id="RTKOfferSetButton_Properties"></a>
### RTKOfferSetButton_Properties

```
struct RTKOfferSetButton_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/buttons/rtk_offer_set_button.nut`

```
rtk_behavior buttonBehavior
int setIndex
int gridItemType
```

<a id="RTKOptInData"></a>
### RTKOptInData

```
struct RTKOptInData
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/rtk_apex_cup_overview.nut`

```
string buttonText
bool showButton
bool showMatchHistoryButton
bool buttonActive
array< RTKCupRulesModel > rulesList
array< RTKGameTagModel > tagsList
RTKOptInDataToolTipModel& tooltipData
```

<a id="RTKOptInDataToolTipModel"></a>
### RTKOptInDataToolTipModel

```
struct RTKOptInDataToolTipModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/rtk_apex_cup_overview.nut`

```
string titleText
string bodyText
bool tooltipActive
```

<a id="RTKPackOpeningSelectionController_GetPackName"></a>
### RTKPackOpeningSelectionController_GetPackName

```
string RTKPackOpeningSelectionController_GetPackName( ItemFlavor pack )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/pack_opening_selection/rtk_pack_opening_selection_controller.nut`

<a id="RTKPackOpeningSelectionController_OnDestroy"></a>
### RTKPackOpeningSelectionController_OnDestroy

```
void RTKPackOpeningSelectionController_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/pack_opening_selection/rtk_pack_opening_selection_controller.nut`

<a id="RTKPackOpeningSelectionController_OnInitialize"></a>
### RTKPackOpeningSelectionController_OnInitialize

```
void RTKPackOpeningSelectionController_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/pack_opening_selection/rtk_pack_opening_selection_controller.nut`

<a id="RTKPackOpeningSelectionController_Properties"></a>
### RTKPackOpeningSelectionController_Properties

```
struct RTKPackOpeningSelectionController_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/pack_opening_selection/rtk_pack_opening_selection_controller.nut`

```
rtk_behavior purchasePacksButton
rtk_behavior lootPoolBrowserButton
rtk_behavior resetButton
rtk_behavior quantityButtonLeft
rtk_behavior quantityButtonLeft2
rtk_behavior openPackButton
rtk_behavior quantityButtonRight1
rtk_behavior quantityButtonRight2
rtk_behavior maxButton
rtk_behavior upgradeButton
rtk_panel packListPanel
```

<a id="RTKPackOpeningSelectionModel"></a>
### RTKPackOpeningSelectionModel

```
struct RTKPackOpeningSelectionModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/pack_opening_selection/rtk_pack_opening_selection_controller.nut`

```
array<RTKPackOpeningSelectionPackData> packData
int selectedPackQuantity = 1
string selectedPackName
bool hasAvailablePacks = true
bool isTopLevel = true
bool isPackBrowsable
bool isControllerModeActive
int selectedPackQuality
string bonusMeterDisclaimer
string wishlistDisclaimer
RTKPackUpgradeData& packUpgradeData
```

<a id="RTKPackOpeningSelectionPackData"></a>
### RTKPackOpeningSelectionPackData

```
struct RTKPackOpeningSelectionPackData
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/pack_opening_selection/rtk_pack_opening_selection_controller.nut`

```
string packName
int quantity
int quality
asset icon
int packGUID
int state = 0
bool canProgressBonusMeter
bool isWishlistPack
bool isWishlistUpgradable
```

<a id="RTKPackUpgradeData"></a>
### RTKPackUpgradeData

```
struct RTKPackUpgradeData
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/pack_opening_selection/rtk_pack_opening_selection_controller.nut`

```
RTKPackUpgradeTooltipData& tooltipData
bool isSelectedPackUpgradable
string price
```

<a id="RTKPackUpgradeTooltipData"></a>
### RTKPackUpgradeTooltipData

```
struct RTKPackUpgradeTooltipData
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/pack_opening_selection/rtk_pack_opening_selection_controller.nut`

```
string bodyText
string subtitleText
bool active
```

<a id="RTKPagination_DeregisterGlobalInput"></a>
### RTKPagination_DeregisterGlobalInput

```
void RTKPagination_DeregisterGlobalInput( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_pagination.nut`

<a id="RTKPagination_FadeInHint"></a>
### RTKPagination_FadeInHint

```
void RTKPagination_FadeInHint( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_pagination.nut`

<a id="RTKPagination_FadeOutHint"></a>
### RTKPagination_FadeOutHint

```
void RTKPagination_FadeOutHint( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_pagination.nut`

<a id="RTKPagination_GetCurrentPage"></a>
### RTKPagination_GetCurrentPage

```
int RTKPagination_GetCurrentPage( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_pagination.nut`

<a id="RTKPagination_GetLastNavType"></a>
### RTKPagination_GetLastNavType

```
string RTKPagination_GetLastNavType( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_pagination.nut`

<a id="RTKPagination_GetTargetPage"></a>
### RTKPagination_GetTargetPage

```
int RTKPagination_GetTargetPage( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_pagination.nut`

<a id="RTKPagination_GetTotalPages"></a>
### RTKPagination_GetTotalPages

```
int RTKPagination_GetTotalPages( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_pagination.nut`

<a id="RTKPagination_GoToPage"></a>
### RTKPagination_GoToPage

```
void RTKPagination_GoToPage( rtk_behavior self, int page, string navType = "", bool animate = true, bool userDriven = false )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_pagination.nut`

<a id="RTKPagination_InitMetaData"></a>
### RTKPagination_InitMetaData

```
void RTKPagination_InitMetaData( string behaviorType, string structType )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_pagination.nut`

<a id="RTKPagination_NextPage"></a>
### RTKPagination_NextPage

```
void RTKPagination_NextPage( rtk_behavior self, string navType = "", bool emitSound = false, bool userDriven = false )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_pagination.nut`

<a id="RTKPagination_OnDestroy"></a>
### RTKPagination_OnDestroy

```
void RTKPagination_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_pagination.nut`

<a id="RTKPagination_OnInitialize"></a>
### RTKPagination_OnInitialize

```
void RTKPagination_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_pagination.nut`

<a id="RTKPagination_OnPreDraw"></a>
### RTKPagination_OnPreDraw

```
void RTKPagination_OnPreDraw( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_pagination.nut`

<a id="RTKPagination_OnVisualChange"></a>
### RTKPagination_OnVisualChange

```
void RTKPagination_OnVisualChange( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_pagination.nut`

<a id="RTKPagination_PrevPage"></a>
### RTKPagination_PrevPage

```
void RTKPagination_PrevPage( rtk_behavior self, string navType = "", bool emitSound = false, bool userDriven = false )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_pagination.nut`

<a id="RTKPagination_Properties"></a>
### RTKPagination_Properties

```
struct RTKPagination_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/rtk_pagination.nut`

```
rtk_panel container
rtk_panel content
rtk_behavior cursorInteract1Area
rtk_behavior cursorInteract2Area
rtk_behavior nextButton
rtk_behavior prevButton
rtk_behavior nextButtonAlt
rtk_behavior prevButtonAlt
rtk_panel paginationButtons
rtk_behavior hintAnimator
rtk_behavior hintAnimatorShoulderButtons
int pages
int startPageIndex = 0
float containerSizeOffset
float lastPageOverflowAllowance
array< string > pageNames = []
array< bool > pipMiscBools
bool vertical
bool autoPagesByContainerContent
bool useContentSizeAsTotalSize
bool panelsAlwaysStartNewPages = false
bool contentAwarePagePositioning = false
bool fillEmptySpace = true
bool canWrap = false
bool forceShowNav = false
bool forceHideNav = false
bool forceHideNavHint = false
bool showNonInteractiveNavButtons = true
bool showNavButtonsOnMKB = true
bool showNavButtonsOnController = true
bool supportShoulderButtonNav = false
bool supportDpadButtonNav = true
bool globalInput = false
bool allowScrollInterupt = true
bool disableHiddenPages = false
bool ignoreInactivePages = false
rtk_behavior animator
void functionref() onScrollStarted
void functionref() onScrollPreStart
void functionref() onScrollFinished
```

<a id="RTKPagination_RefreshNavButtons"></a>
### RTKPagination_RefreshNavButtons

```
void RTKPagination_RefreshNavButtons( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_pagination.nut`

<a id="RTKPagination_RegisterGlobalInput"></a>
### RTKPagination_RegisterGlobalInput

```
void RTKPagination_RegisterGlobalInput( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_pagination.nut`

<a id="RTKPagination_SetPositionToPageNoAnim"></a>
### RTKPagination_SetPositionToPageNoAnim

```
void RTKPagination_SetPositionToPageNoAnim( rtk_behavior self, bool invokeScrollEvents = false )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_pagination.nut`

<a id="RTKPaginationBinder_OnInitialize"></a>
### RTKPaginationBinder_OnInitialize

```
void RTKPaginationBinder_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/components/rtk_pagination_binder_controller.nut`

<a id="RTKPaginationBinder_Properties"></a>
### RTKPaginationBinder_Properties

```
struct RTKPaginationBinder_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/components/rtk_pagination_binder_controller.nut`

```
string pathToModel
rtk_behavior paginationBehavior
string indexPropName
rtk_panel pipParentPanel
string pathToPipModel
rtk_behavior cursorInteractBehavior
rtk_behavior cursorInteractBehaviorExtra
rtk_behavior hintAnimatorBehavior
rtk_behavior pipListBinder
rtk_behavior nextButton
rtk_behavior prevButton
rtk_behavior nextButtonAlt
rtk_behavior prevButtonAlt
bool isVertical
bool canWrap
bool useLRTriggers = false
bool useMouseWheel = true
float updateDelay = 0.1
int maxPips
void functionref() onPageChange
```

<a id="RTKPaginationBinder_SetInitPageIndex"></a>
### RTKPaginationBinder_SetInitPageIndex

```
void RTKPaginationBinder_SetInitPageIndex( rtk_behavior self, int pageIndex )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/components/rtk_pagination_binder_controller.nut`

<a id="RTKPaginationPip"></a>
### RTKPaginationPip

```
struct RTKPaginationPip
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/rtk_pagination.nut`

```
bool isActive = false
string name = ""
bool miscBool = false
```

<a id="RTKPaginationPipModel"></a>
### RTKPaginationPipModel

```
struct RTKPaginationPipModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/components/rtk_pagination_binder_controller.nut`

```
int buttonState
```

<a id="RTKPanelImageButtonModal_AddOption"></a>
### RTKPanelImageButtonModal_AddOption

```
void RTKPanelImageButtonModal_AddOption( int id, string title = "", string description = "", string lockDescription = "", asset image = $"", void functionref() onClick = null, int state = ePanelImageButtonState.AVAILABLE )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/dialogs/rtk_panel_image_button_modal_controller.nut`

<a id="RTKPanelImageButtonModal_CancelSelection"></a>
### RTKPanelImageButtonModal_CancelSelection

```
void RTKPanelImageButtonModal_CancelSelection(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/dialogs/rtk_panel_image_button_modal_controller.nut`

<a id="RTKPanelImageButtonModal_ChangeBackButtonText"></a>
### RTKPanelImageButtonModal_ChangeBackButtonText

```
void RTKPanelImageButtonModal_ChangeBackButtonText( string gamepadLabel, string mouseLabel = "" )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/dialogs/rtk_panel_image_button_modal_controller.nut`

<a id="RTKPanelImageButtonModal_ChangeOptionStateById"></a>
### RTKPanelImageButtonModal_ChangeOptionStateById

```
void RTKPanelImageButtonModal_ChangeOptionStateById( int id, int state )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/dialogs/rtk_panel_image_button_modal_controller.nut`

<a id="RTKPanelImageButtonModal_GetCurrentMenuId"></a>
### RTKPanelImageButtonModal_GetCurrentMenuId

```
string RTKPanelImageButtonModal_GetCurrentMenuId(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/dialogs/rtk_panel_image_button_modal_controller.nut`

<a id="RTKPanelImageButtonModal_InitPanelImageButtonModal"></a>
### RTKPanelImageButtonModal_InitPanelImageButtonModal

```
void RTKPanelImageButtonModal_InitPanelImageButtonModal( var newMenuArg )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/dialogs/rtk_panel_image_button_modal_controller.nut`

<a id="RTKPanelImageButtonModal_OnDestroy"></a>
### RTKPanelImageButtonModal_OnDestroy

```
void RTKPanelImageButtonModal_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/dialogs/rtk_panel_image_button_modal_controller.nut`

<a id="RTKPanelImageButtonModal_OnInitialize"></a>
### RTKPanelImageButtonModal_OnInitialize

```
void RTKPanelImageButtonModal_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/dialogs/rtk_panel_image_button_modal_controller.nut`

<a id="RTKPanelImageButtonModal_Show"></a>
### RTKPanelImageButtonModal_Show

```
void RTKPanelImageButtonModal_Show( string menuId, string title = "", void functionref() onInitialize = null, void functionref() onNavigateBack = null )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/dialogs/rtk_panel_image_button_modal_controller.nut`

<a id="RTKPanelImageButtonModel"></a>
### RTKPanelImageButtonModel

```
struct RTKPanelImageButtonModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/dialogs/rtk_panel_image_button_modal_controller.nut`

```
string title
array<RTKPanelImageData> itemsArray
```

<a id="RTKPanelImageData"></a>
### RTKPanelImageData

```
struct RTKPanelImageData
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/dialogs/rtk_panel_image_button_modal_controller.nut`

```
int id
asset image
string title
string description
string lockDescription
int state
```

<a id="RTKPlayerDataModel"></a>
### RTKPlayerDataModel

```
struct RTKPlayerDataModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/rtk_apex_cup_menu.nut`

```
array <RTKSummaryBreakdownRowModel> summaryList
string playerName = ""
string playerHardware = ""
string playerLegendName = ""
string playerPoints = ""
asset playerAssetPath
```

<a id="RTKPlayerProfileInspectButton_InitMetaData"></a>
### RTKPlayerProfileInspectButton_InitMetaData

```
void RTKPlayerProfileInspectButton_InitMetaData( string behaviorType, string structType )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/buttons/rtk_inspect_button.nut`

<a id="RTKPlayerProfileInspectButton_OnEnable"></a>
### RTKPlayerProfileInspectButton_OnEnable

```
void RTKPlayerProfileInspectButton_OnEnable( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/buttons/rtk_inspect_button.nut`

<a id="RTKPlayerProfileInspectButton_Properties"></a>
### RTKPlayerProfileInspectButton_Properties

```
struct RTKPlayerProfileInspectButton_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/buttons/rtk_inspect_button.nut`

```
string playerName = ""
string playerHardware = ""
string playerUID = ""
bool fromRankedLadder
```

<a id="RTKPlayInboxButton_OnDestroy"></a>
### RTKPlayInboxButton_OnDestroy

```
void RTKPlayInboxButton_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/play/components/rtk_play_inbox_button_controller.nut`

<a id="RTKPlayInboxButton_OnInitialize"></a>
### RTKPlayInboxButton_OnInitialize

```
void RTKPlayInboxButton_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/play/components/rtk_play_inbox_button_controller.nut`

<a id="RTKPlayInboxButton_Properties"></a>
### RTKPlayInboxButton_Properties

```
struct RTKPlayInboxButton_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/play/components/rtk_play_inbox_button_controller.nut`

```
rtk_behavior button
```

<a id="RTKPlayInboxButton_SetHasOpenedInboxScreen"></a>
### RTKPlayInboxButton_SetHasOpenedInboxScreen

```
void RTKPlayInboxButton_SetHasOpenedInboxScreen( bool hasOpened = true )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/play/components/rtk_play_inbox_button_controller.nut`

<a id="RTKPlayInboxButtonScreenModel"></a>
### RTKPlayInboxButtonScreenModel

```
struct RTKPlayInboxButtonScreenModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/play/components/rtk_play_inbox_button_controller.nut`

```
int unreadMessages
bool hasUrgentMessages
bool hasGifts
bool isMoreInfoVisible
```

<a id="RTKPlayLTMAbout_OnInitialize"></a>
### RTKPlayLTMAbout_OnInitialize

```
void RTKPlayLTMAbout_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/play/components/rtk_play_ltm_about_controller.nut`

<a id="RTKPlayLTMAbout_OnPreDestroy"></a>
### RTKPlayLTMAbout_OnPreDestroy

```
void RTKPlayLTMAbout_OnPreDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/play/components/rtk_play_ltm_about_controller.nut`

<a id="RTKPlayLTMAbout_Properties"></a>
### RTKPlayLTMAbout_Properties

```
struct RTKPlayLTMAbout_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/play/components/rtk_play_ltm_about_controller.nut`

```
rtk_behavior button
```

<a id="RTKPostgamePass_Struct"></a>
### RTKPostgamePass_Struct

```
struct RTKPostgamePass_Struct
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/post_game/passes/rtk_postgame_passes_controller.nut`

```
string displayName = ""
bool passIsComplete = false
int xpEarnedText = 0
string xpEarnedExplainationText = ""
string xpShortProgressText = ""
string xpProgressText = ""
asset xpAssetPath = $""
float xpAssetHeight = 24
float xpAssetWidth = 24
string boostProgressText = ""
string boostProgressTitle = ""
asset boostAssetPath = $""
string ownershipName = ""
int ownershipTier = 0
asset ownershipTierAsset = $""
string rewardText = ""
asset badgeSubstituteAssetPath = $""
asset badgeAssetPath = $" "
int prevBadgeTier = 0
int badgeTier = 0
float xpCurrentPercent = 0.0
float xpPreviousPercent = 0.0
array< RTKBrowseLootPoolItem > rewards
int passIndex = -2
array< RTKAngledProgressBarExtensions_Struct > animationStates
bool seen = false
int layout = ePostgamePassLayout.COLLAPSED
bool fitImage = false
```

<a id="RTKPostgamePasses_InitMetaData"></a>
### RTKPostgamePasses_InitMetaData

```
void RTKPostgamePasses_InitMetaData( string behaviorType, string structType )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/post_game/passes/rtk_postgame_passes_controller.nut`

<a id="RTKPostgamePasses_OnDestroy"></a>
### RTKPostgamePasses_OnDestroy

```
void RTKPostgamePasses_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/post_game/passes/rtk_postgame_passes_controller.nut`

<a id="RTKPostgamePasses_OnInitialize"></a>
### RTKPostgamePasses_OnInitialize

```
void RTKPostgamePasses_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/post_game/passes/rtk_postgame_passes_controller.nut`

<a id="RTKPostgamePasses_OnPreDestroy"></a>
### RTKPostgamePasses_OnPreDestroy

```
void RTKPostgamePasses_OnPreDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/post_game/passes/rtk_postgame_passes_controller.nut`

<a id="RTKPostgamePasses_Properties"></a>
### RTKPostgamePasses_Properties

```
struct RTKPostgamePasses_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/post_game/passes/rtk_postgame_passes_controller.nut`

```
rtk_behavior topPagination
rtk_panel listBinder
rtk_behavior leftArrow
rtk_behavior rightArrow
```

<a id="RTKPostgamePassesControllerPanel_ModelStruct"></a>
### RTKPostgamePassesControllerPanel_ModelStruct

```
struct RTKPostgamePassesControllerPanel_ModelStruct
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/post_game/passes/rtk_postgame_passes_controller.nut`

```
array< RTKPostgamePass_Struct > passes
array< RTKChallengeItemModel > challengesProgressed
array< RTKChallengeItemModel > challengesSuggested
array< RTKChallengeItemModel > trials
int focusedPassIndex = -1
int passCount = -1
bool showNavigationPips = true
bool shrinkNavigationPips = false
bool showNavigationArrows = true
```

<a id="RTKPostgameProgression_GetAccountXPDataFromTotalXP"></a>
### RTKPostgameProgression_GetAccountXPDataFromTotalXP

```
AccountXPData RTKPostgameProgression_GetAccountXPDataFromTotalXP( int XP, bool isBoosted, int bonusXP )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/post_game/progression/rtk_postgame_progression_controller.nut`

<a id="RTKPostgameProgression_InitMetaData"></a>
### RTKPostgameProgression_InitMetaData

```
void RTKPostgameProgression_InitMetaData( string behaviorType, string structType )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/post_game/progression/rtk_postgame_progression_controller.nut`

<a id="RTKPostgameProgression_OnDestroy"></a>
### RTKPostgameProgression_OnDestroy

```
void RTKPostgameProgression_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/post_game/progression/rtk_postgame_progression_controller.nut`

<a id="RTKPostgameProgression_OnInitialize"></a>
### RTKPostgameProgression_OnInitialize

```
void RTKPostgameProgression_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/post_game/progression/rtk_postgame_progression_controller.nut`

<a id="RTKPostgameProgression_OnPreDestroy"></a>
### RTKPostgameProgression_OnPreDestroy

```
void RTKPostgameProgression_OnPreDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/post_game/progression/rtk_postgame_progression_controller.nut`

<a id="RTKPostgameProgression_Properties"></a>
### RTKPostgameProgression_Properties

```
struct RTKPostgameProgression_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/post_game/progression/rtk_postgame_progression_controller.nut`

```
rtk_behavior topPagination
rtk_behavior accountPagination
rtk_panel contentPanel
rtk_behavior rankedButton
rtk_behavior rankedEventButton
rtk_behavior accountButton
rtk_panel accountProgression
rtk_behavior weaponsButton
rtk_behavior progressBarAnimator
rtk_behavior labelAnimator
rtk_behavior accProgressBarAnimator
```

<a id="RTKPostgameProgressionControllerPanel_ModelStruct"></a>
### RTKPostgameProgressionControllerPanel_ModelStruct

```
struct RTKPostgameProgressionControllerPanel_ModelStruct
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/post_game/progression/rtk_postgame_progression_controller.nut`

```
bool enableRanked = false
bool showRanked = false
bool enableRankedEvent = false
bool showRankedEvent = false
string ladderSubTitle = " "
bool enableAccount = false
bool showAccount = false
bool enableWeapons = false
bool showWeapons = false
array< RTKPostgamePass_Struct > passes
```

<a id="RTKPostgameProgressionRewardItem_Struct"></a>
### RTKPostgameProgressionRewardItem_Struct

```
struct RTKPostgameProgressionRewardItem_Struct
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/post_game/progression/rtk_postgame_progression_controller.nut`

```
int guid
string name = ""
int quality = 0
int quantity = 1
asset image = $""
asset backgroundImage = $""
asset eventImage = $""
vector frameColor = <1.0, 1.0, 1.0>
vector backgroundColor = <1.0, 1.0, 1.0>
```

<a id="RTKPostgameProgressionTile_Struct"></a>
### RTKPostgameProgressionTile_Struct

```
struct RTKPostgameProgressionTile_Struct
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/post_game/progression/rtk_postgame_progression_controller.nut`

```
string displayName = ""
string xpEarnedText = ""
string xpEarnedExplainationText = ""
string xpProgressText = ""
asset curBadgeAssetPath = $" "
asset nextBadgeAssetPath = $" "
int curBadgeTier = 0
int nextBadgeTier = 0
float xpCurrentPercent = 0.0
string rewardText = ""
array< RTKPostgameProgressionRewardItem_Struct > rewards
string rumblePositionText = ""
string rumblePositionExplanationText = ""
string rumbleMatchesText = ""
string rumbleMatchesExplanationText = ""
```

<a id="RTKPostgameProgressionWeaponMastery_Struct"></a>
### RTKPostgameProgressionWeaponMastery_Struct

```
struct RTKPostgameProgressionWeaponMastery_Struct
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/post_game/progression/rtk_postgame_progression_controller.nut`

```
string displayName = ""
string value = ""
```

<a id="RTKPostgameProgressionWeaponTile_Struct"></a>
### RTKPostgameProgressionWeaponTile_Struct

```
struct RTKPostgameProgressionWeaponTile_Struct
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/post_game/progression/rtk_postgame_progression_controller.nut`

```
string title = ""
string weaponsUsedLabel = ""
string celebrationsLabel = ""
```

<a id="RTKPostgameProgressionXPBreakdownItem_Struct"></a>
### RTKPostgameProgressionXPBreakdownItem_Struct

```
struct RTKPostgameProgressionXPBreakdownItem_Struct
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/post_game/progression/rtk_postgame_progression_controller.nut`

```
string displayName = ""
string value = ""
```

<a id="RTKPostgameProgressionXPSummaryItem_Struct"></a>
### RTKPostgameProgressionXPSummaryItem_Struct

```
struct RTKPostgameProgressionXPSummaryItem_Struct
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/post_game/progression/rtk_postgame_progression_controller.nut`

```
string displayName = ""
string value = ""
```

<a id="RTKPostGameTotalXpModel"></a>
### RTKPostGameTotalXpModel

```
struct RTKPostGameTotalXpModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/post_game/progression/rtk_postgame_progression_controller.nut`

```
int baseXP
int totalXP
int boostsApplied
```

<a id="RTKPostGameWeaponsPanel_OnDestroy"></a>
### RTKPostGameWeaponsPanel_OnDestroy

```
void RTKPostGameWeaponsPanel_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/post_game/weapons/rtk_postgame_weapons_controller.nut`

<a id="RTKPostGameWeaponsPanel_OnInitialize"></a>
### RTKPostGameWeaponsPanel_OnInitialize

```
void RTKPostGameWeaponsPanel_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/post_game/weapons/rtk_postgame_weapons_controller.nut`

<a id="RTKPostGameWeaponTrialCelebrations_OnDestroy"></a>
### RTKPostGameWeaponTrialCelebrations_OnDestroy

```
void RTKPostGameWeaponTrialCelebrations_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/post_game/weapons/rtk_postgame_weapon_trial_celebrations_controller.nut`

<a id="RTKPostGameWeaponTrialCelebrations_OnInitialize"></a>
### RTKPostGameWeaponTrialCelebrations_OnInitialize

```
void RTKPostGameWeaponTrialCelebrations_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/post_game/weapons/rtk_postgame_weapon_trial_celebrations_controller.nut`

<a id="RTKPostGameWeaponTrialCelebrations_Properties"></a>
### RTKPostGameWeaponTrialCelebrations_Properties

```
struct RTKPostGameWeaponTrialCelebrations_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/post_game/weapons/rtk_postgame_weapon_trial_celebrations_controller.nut`

```
rtk_behavior animator
rtk_panel trialsList
rtk_behavior trialsTweenStagger
rtk_panel trialIconList
rtk_panel trialsCompleteHeader
rtk_panel celebrationWeaponIcons
rtk_panel ultimateTrialsList
```

<a id="RTKPostGameXpRewardsModel"></a>
### RTKPostGameXpRewardsModel

```
struct RTKPostGameXpRewardsModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/post_game/progression/rtk_postgame_progression_controller.nut`

```
asset icon
string value
```

<a id="RTKProgressionModifiersBoost_OnDestroy"></a>
### RTKProgressionModifiersBoost_OnDestroy

```
void RTKProgressionModifiersBoost_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/progression_modifiers/info/rtk_progression_modifiers_controller.nut`

<a id="RTKProgressionModifiersBoost_OnInitialize"></a>
### RTKProgressionModifiersBoost_OnInitialize

```
void RTKProgressionModifiersBoost_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/progression_modifiers/info/rtk_progression_modifiers_controller.nut`

<a id="RTKProgressionModifiersBoostModel"></a>
### RTKProgressionModifiersBoostModel

```
struct RTKProgressionModifiersBoostModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/progression_modifiers/info/rtk_progression_modifiers_controller.nut`

```
string title
vector color
string desc
string requisiteDesc
string tooltip
string modifierQuantity
asset icon
int endTime
```

<a id="RTKPropertySetterButton_OnInitialize"></a>
### RTKPropertySetterButton_OnInitialize

```
void RTKPropertySetterButton_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/buttons/rtk_property_setter_button.nut`

<a id="RTKPropertySetterButton_Properties"></a>
### RTKPropertySetterButton_Properties

```
struct RTKPropertySetterButton_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/buttons/rtk_property_setter_button.nut`

```
rtk_behavior buttonBehavior
rtk_behavior targetBehavior
string propertyName
int propertyType
bool propertyValueBool
int propertyValueInt
float propertyValueFloat
vector propertyValueFloat3
string propertyValueString
asset propertyValueAsset
rtk_panel propertyValuePanel
rtk_behavior propertyValueBehavior
```

<a id="RTKPurchasePackSelectionButtonModel"></a>
### RTKPurchasePackSelectionButtonModel

```
struct RTKPurchasePackSelectionButtonModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/dialogs/rtk_purchase_pack_selection_controller.nut`

```
string originalPrice
string price
int packQuantity
int discount
```

<a id="RTKPurchasePackSelectionModel"></a>
### RTKPurchasePackSelectionModel

```
struct RTKPurchasePackSelectionModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/dialogs/rtk_purchase_pack_selection_controller.nut`

```
string title
string guaranteedInfo
bool isGift
RTKPurchasePackRateSectionInfo& eventItemsSection
RTKPurchasePackRateSectionInfo& standardItemsSection
RTKPurchasePackRateSectionInfo& multiItemsSection
RTKPurchasePackPriceSectionInfo& priceSection
array<RTKPurchasePackInformationLines> infoLines
int purchaseButtonState
```

<a id="RTKPurchasePackSelectionPanel_OnDestroy"></a>
### RTKPurchasePackSelectionPanel_OnDestroy

```
void RTKPurchasePackSelectionPanel_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/dialogs/rtk_purchase_pack_selection_controller.nut`

<a id="RTKPurchasePackSelectionPanel_OnInitialize"></a>
### RTKPurchasePackSelectionPanel_OnInitialize

```
void RTKPurchasePackSelectionPanel_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/dialogs/rtk_purchase_pack_selection_controller.nut`

<a id="RTKPurchasePackSelectionPanel_Properties"></a>
### RTKPurchasePackSelectionPanel_Properties

```
struct RTKPurchasePackSelectionPanel_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/dialogs/rtk_purchase_pack_selection_controller.nut`

```
rtk_behavior cancelButton
rtk_behavior purchaseButton
rtk_panel packButtonsList
```

<a id="RTKPurchaseRetroPackSelectionButtonModel"></a>
### RTKPurchaseRetroPackSelectionButtonModel

```
struct RTKPurchaseRetroPackSelectionButtonModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/dialogs/rtk_purchase_retro_pack_selection_controller.nut`

```
string originalPrice
string price
int packQuantity
int discount
```

<a id="RTKPurchaseRetroPackSelectionModel"></a>
### RTKPurchaseRetroPackSelectionModel

```
struct RTKPurchaseRetroPackSelectionModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/dialogs/rtk_purchase_retro_pack_selection_controller.nut`

```
string title
string header
string guaranteedInfo
bool isGift
bool isPurchaseModal
RTKPurchasePackRateSectionInfo& eventItemsSection
RTKPurchasePackRateSectionInfo& standardItemsSection
RTKPurchasePackPriceSectionInfo& priceSection
array<string> infoLines
array<string> possibleItems
int purchaseButtonState
int cancelButtonState
```

<a id="RTKPurchaseRetroPackSelectionPanel_OnDestroy"></a>
### RTKPurchaseRetroPackSelectionPanel_OnDestroy

```
void RTKPurchaseRetroPackSelectionPanel_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/dialogs/rtk_purchase_retro_pack_selection_controller.nut`

<a id="RTKPurchaseRetroPackSelectionPanel_OnInitialize"></a>
### RTKPurchaseRetroPackSelectionPanel_OnInitialize

```
void RTKPurchaseRetroPackSelectionPanel_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/dialogs/rtk_purchase_retro_pack_selection_controller.nut`

<a id="RTKPurchaseRetroPackSelectionPanel_Properties"></a>
### RTKPurchaseRetroPackSelectionPanel_Properties

```
struct RTKPurchaseRetroPackSelectionPanel_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/dialogs/rtk_purchase_retro_pack_selection_controller.nut`

```
rtk_behavior cancelButton
rtk_behavior purchaseButton
rtk_panel packButtonsList
```

<a id="RTKRadioPlayLayerModel"></a>
### RTKRadioPlayLayerModel

```
struct RTKRadioPlayLayerModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/radio_play/rtk_radio_play_controller.nut`

```
array< asset > ruis = []
array< float > durations = []
array< string > sounds = []
```

<a id="RTKRadioPlayScreen_InitMetaData"></a>
### RTKRadioPlayScreen_InitMetaData

```
void RTKRadioPlayScreen_InitMetaData( string behaviorType, string structType )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/radio_play/rtk_radio_play_controller.nut`

<a id="RTKRadioPlayScreen_OnDestroy"></a>
### RTKRadioPlayScreen_OnDestroy

```
void RTKRadioPlayScreen_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/radio_play/rtk_radio_play_controller.nut`

<a id="RTKRadioPlayScreen_OnInitialize"></a>
### RTKRadioPlayScreen_OnInitialize

```
void RTKRadioPlayScreen_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/radio_play/rtk_radio_play_controller.nut`

<a id="RTKRadioPlayScreen_Properties"></a>
### RTKRadioPlayScreen_Properties

```
struct RTKRadioPlayScreen_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/radio_play/rtk_radio_play_controller.nut`

```
rtk_behavior ruiAnimation
```

<a id="RTKRankedBadge_OnDrawBegin"></a>
### RTKRankedBadge_OnDrawBegin

```
void RTKRankedBadge_OnDrawBegin( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_ranked_badge.nut`

<a id="RTKRankedBadge_OnInitialize"></a>
### RTKRankedBadge_OnInitialize

```
void RTKRankedBadge_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_ranked_badge.nut`

<a id="RTKRankedBadge_Properties"></a>
### RTKRankedBadge_Properties

```
struct RTKRankedBadge_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/rtk_ranked_badge.nut`

```
asset badgeRuiAsset
asset rankedIcon
asset rankedIconOverlay
bool isPlacementMode = false
int completedMatches
int maxMatches = 10
bool useDynamicPips = false
bool isPromotional = false
bool showDemoteProtection = false
int startPip
array<bool> wonMatches
string emblemText
int emblemDisplayMode
int ladderPosition
int rankScore
int protectionCurrent
```

<a id="RTKRankedBadgeModel"></a>
### RTKRankedBadgeModel

```
struct RTKRankedBadgeModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/player_stats/rtk_stats_screen_controller.nut`

```
asset badgeRuiAsset
string rankedIconOverlay
string rankedIcon
string badgeLabel
string splitLabel
bool isPlacementMode
bool isLadderOnlyRank
int completedMatches
int maxMatches
bool useDynamicPips
bool isPromotional
int startPip
array<bool> wonMatches
string emblemText
int emblemDisplayMode
int ladderPosition
int rankScore
string divisionName
vector rankColor
string tooltipTitle
string tooltipBody
bool showDemoteProtection
int protectionCurrent
```

<a id="RTKRankedProgressModel"></a>
### RTKRankedProgressModel

```
struct RTKRankedProgressModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/player_stats/rtk_stats_screen_controller.nut`

```
RTKRankedBadgeModel& badge1
RTKRankedBadgeModel& badge2
bool isDoubleBadges
bool showBadge1
bool showBadge2
```

<a id="RTKRankedPromotionTrial"></a>
### RTKRankedPromotionTrial

```
struct RTKRankedPromotionTrial
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/ranked_promos/rtk_ranked_promos_screen_controller.nut`

```
bool active
string description
int statGoal
int statCurrent
vector progressBarColor
```

<a id="RTKRankedPromotionTrials_InitMetaData"></a>
### RTKRankedPromotionTrials_InitMetaData

```
void RTKRankedPromotionTrials_InitMetaData( string behaviorType, string structType )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/ranked_promos/rtk_ranked_promos_screen_controller.nut`

<a id="RTKRankedPromotionTrials_OnDestroy"></a>
### RTKRankedPromotionTrials_OnDestroy

```
void RTKRankedPromotionTrials_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/ranked_promos/rtk_ranked_promos_screen_controller.nut`

<a id="RTKRankedPromotionTrials_OnDrawEnd"></a>
### RTKRankedPromotionTrials_OnDrawEnd

```
void RTKRankedPromotionTrials_OnDrawEnd( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/ranked_promos/rtk_ranked_promos_screen_controller.nut`

<a id="RTKRankedPromotionTrials_OnEnable"></a>
### RTKRankedPromotionTrials_OnEnable

```
void RTKRankedPromotionTrials_OnEnable( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/ranked_promos/rtk_ranked_promos_screen_controller.nut`

<a id="RTKRankedPromotionTrials_OnInitialize"></a>
### RTKRankedPromotionTrials_OnInitialize

```
void RTKRankedPromotionTrials_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/ranked_promos/rtk_ranked_promos_screen_controller.nut`

<a id="RTKRankedPromotionTrials_PopulateTrialsDataModel"></a>
### RTKRankedPromotionTrials_PopulateTrialsDataModel

```
void RTKRankedPromotionTrials_PopulateTrialsDataModel( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/ranked_promos/rtk_ranked_promos_screen_controller.nut`

<a id="RTKRankedPromotionTrials_Properties"></a>
### RTKRankedPromotionTrials_Properties

```
struct RTKRankedPromotionTrials_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/ranked_promos/rtk_ranked_promos_screen_controller.nut`

```
rtk_behavior expandButton
rtk_behavior contentVerticalContainer
rtk_panel trialsPanel
rtk_panel containerPanel
```

<a id="RTKRankedPromotionTrials_ToggleExpander"></a>
### RTKRankedPromotionTrials_ToggleExpander

```
void RTKRankedPromotionTrials_ToggleExpander( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/ranked_promos/rtk_ranked_promos_screen_controller.nut`

<a id="RTKRankedPromotionTrialsData"></a>
### RTKRankedPromotionTrialsData

```
struct RTKRankedPromotionTrialsData
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/ranked_promos/rtk_ranked_promos_screen_controller.nut`

```
bool hasTrial
int trialsAttempts
int maxTrialsAttempts
int trialsCount
array<RTKRankedPromotionTrial> trials
bool isExpanderEnabled
bool isTrialPanelExpanded
```

<a id="RTKRankedRumble_SaveLeaderboardLastViewedTier"></a>
### RTKRankedRumble_SaveLeaderboardLastViewedTier

```
void RTKRankedRumble_SaveLeaderboardLastViewedTier(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/rumble_ranked_v2/rtk_ranked_rumble_leaderboard_controller.nut`

<a id="RTKRankedRumbleButton_OnDestroy"></a>
### RTKRankedRumbleButton_OnDestroy

```
void RTKRankedRumbleButton_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/rumble_ranked_v2/rtk_ranked_rumble_button_controller.nut`

<a id="RTKRankedRumbleButton_OnInitialize"></a>
### RTKRankedRumbleButton_OnInitialize

```
void RTKRankedRumbleButton_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/rumble_ranked_v2/rtk_ranked_rumble_button_controller.nut`

<a id="RTKRankedRumbleButton_Properties"></a>
### RTKRankedRumbleButton_Properties

```
struct RTKRankedRumbleButton_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/rumble_ranked_v2/rtk_ranked_rumble_button_controller.nut`

```
rtk_behavior buttonBehavior
rtk_behavior timerBehavior
```

<a id="RTKRankedRumbleButtonInfo"></a>
### RTKRankedRumbleButtonInfo

```
struct RTKRankedRumbleButtonInfo
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/rumble_ranked_v2/rtk_ranked_rumble_button_controller.nut`

```
bool visible
string title
int endTime
int state
string timerFormat
```

<a id="RTKRankedRumbleLeaderboard_OnDestroy"></a>
### RTKRankedRumbleLeaderboard_OnDestroy

```
void RTKRankedRumbleLeaderboard_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/rumble_ranked_v2/rtk_ranked_rumble_leaderboard_controller.nut`

<a id="RTKRankedRumbleLeaderboard_OnInitialize"></a>
### RTKRankedRumbleLeaderboard_OnInitialize

```
void RTKRankedRumbleLeaderboard_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/rumble_ranked_v2/rtk_ranked_rumble_leaderboard_controller.nut`

<a id="RTKRankedRumbleLeaderboard_Properties"></a>
### RTKRankedRumbleLeaderboard_Properties

```
struct RTKRankedRumbleLeaderboard_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/rumble_ranked_v2/rtk_ranked_rumble_leaderboard_controller.nut`

```
rtk_behavior scrollToMeButtonBehavior
rtk_behavior rankingScrollViewBehavior
rtk_panel rankingScrollViewContentPanel
int currentTier = 1
```

<a id="RTKRankedRumbleLeaderboardModel"></a>
### RTKRankedRumbleLeaderboardModel

```
struct RTKRankedRumbleLeaderboardModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/rumble_ranked_v2/rtk_ranked_rumble_leaderboard_controller.nut`

```
bool playerCanAccessRanked = true
bool rumbleHasStarted = true
bool rumbleHasEnoughPlayers = true
int rumbleHardPickTime
int topMatchesCount = 0
string playerTierText = " "
string playerPositionText = " "
string playerTotalRPGainsText = " "
string nextTierTargetText = ""
int currentTierIndex = 0
array<RTKRankedRumbleLeaderboardPlayerTierModel> playerTiers
array<RTKRankedRumbleLeaderboardPlayerModel> currentTierPlayers
array<RTKRankedRumbleRewardModel> currentTierRewards
string rewardHeaderText
string rewardHeaderSubText
int totalLadderPopulation
int maxLadderPopulation = 100
```

<a id="RTKRankedRumbleLeaderboardPlayerModel"></a>
### RTKRankedRumbleLeaderboardPlayerModel

```
struct RTKRankedRumbleLeaderboardPlayerModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/rumble_ranked_v2/rtk_ranked_rumble_leaderboard_controller.nut`

```
int index
string placement
string displayName
string name
string hardware
string playerUID
string points
int positionMovement = eLeaderBoardPositionMovement.NONE
```

<a id="RTKRankedRumbleLeaderboardPlayerTierModel"></a>
### RTKRankedRumbleLeaderboardPlayerTierModel

```
struct RTKRankedRumbleLeaderboardPlayerTierModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/rumble_ranked_v2/rtk_ranked_rumble_leaderboard_controller.nut`

```
int population
int tier
string tierButtonText
bool isCurrentTier
bool isLocalPlayerTier
rtk_behavior screenBehavior
```

<a id="RTKRankedRumbleLeaderboardRewardTierModel"></a>
### RTKRankedRumbleLeaderboardRewardTierModel

```
struct RTKRankedRumbleLeaderboardRewardTierModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/rumble_ranked_v2/rtk_ranked_rumble_leaderboard_controller.nut`

```
array<RTKRankedRumbleRewardModel> rewards
```

<a id="RTKRankedRumbleOverview_OnDestroy"></a>
### RTKRankedRumbleOverview_OnDestroy

```
void RTKRankedRumbleOverview_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/rumble_ranked_v2/rtk_ranked_rumble_overview_controller.nut`

<a id="RTKRankedRumbleOverview_OnInitialize"></a>
### RTKRankedRumbleOverview_OnInitialize

```
void RTKRankedRumbleOverview_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/rumble_ranked_v2/rtk_ranked_rumble_overview_controller.nut`

<a id="RTKRankedRumbleOverview_Properties"></a>
### RTKRankedRumbleOverview_Properties

```
struct RTKRankedRumbleOverview_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/rumble_ranked_v2/rtk_ranked_rumble_overview_controller.nut`

```
rtk_behavior buttonBehavior
```

<a id="RTKRankedRumbleOverviewInfo"></a>
### RTKRankedRumbleOverviewInfo

```
struct RTKRankedRumbleOverviewInfo
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/rumble_ranked_v2/rtk_ranked_rumble_overview_controller.nut`

```
array< RTKRankedRumbleRewardTier > rewardsTier
array< RTKCupRulesModel > rulesList
array< RTKCupRulesModel > rewardsInfoList
bool challengeButtonInteractive
```

<a id="RTKRankedRumbleRewardModel"></a>
### RTKRankedRumbleRewardModel

```
struct RTKRankedRumbleRewardModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/rumble_ranked_v2/rtk_ranked_rumble_overview_controller.nut`

```
int rewardFlavGUID
asset rewardAsset
int rewardQuality
int rewardAmount
```

<a id="RTKRankedRumbleRewardTier"></a>
### RTKRankedRumbleRewardTier

```
struct RTKRankedRumbleRewardTier
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/rumble_ranked_v2/rtk_ranked_rumble_overview_controller.nut`

```
array<RTKRankedRumbleRewardModel> rewards
bool isCurrentTier
string tier
string tierPercent
```

<a id="RTKRankedRumbleTopMatches_OnDestroy"></a>
### RTKRankedRumbleTopMatches_OnDestroy

```
void RTKRankedRumbleTopMatches_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/rumble_ranked_v2/rtk_ranked_rumble_top_matches_controller.nut`

<a id="RTKRankedRumbleTopMatches_OnInitialize"></a>
### RTKRankedRumbleTopMatches_OnInitialize

```
void RTKRankedRumbleTopMatches_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/rumble_ranked_v2/rtk_ranked_rumble_top_matches_controller.nut`

<a id="RTKRankedRumbleTopMatches_Properties"></a>
### RTKRankedRumbleTopMatches_Properties

```
struct RTKRankedRumbleTopMatches_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/rumble_ranked_v2/rtk_ranked_rumble_top_matches_controller.nut`

```
rtk_behavior topMatchesListBinder
```

<a id="RTKRankedRumbleTopMatchesInfo"></a>
### RTKRankedRumbleTopMatchesInfo

```
struct RTKRankedRumbleTopMatchesInfo
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/rumble_ranked_v2/rtk_ranked_rumble_top_matches_controller.nut`

```
bool showMatchesCount
bool minMatchesCompleted
bool isLocked
bool isReplacedMatch
string headerText
int top10Total
int numMatches
int currentMatchIndex
int totalMatchCount
int topMatchesCount
```

<a id="RTKRankedRumbleWeekTimer_OnDestroy"></a>
### RTKRankedRumbleWeekTimer_OnDestroy

```
void RTKRankedRumbleWeekTimer_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/rumble_ranked_v2/rtk_ranked_rumble_week_timer_controller.nut`

<a id="RTKRankedRumbleWeekTimer_OnInitialize"></a>
### RTKRankedRumbleWeekTimer_OnInitialize

```
void RTKRankedRumbleWeekTimer_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/rumble_ranked_v2/rtk_ranked_rumble_week_timer_controller.nut`

<a id="RTKRankedRumbleWeekTimerInfo"></a>
### RTKRankedRumbleWeekTimerInfo

```
struct RTKRankedRumbleWeekTimerInfo
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/rumble_ranked_v2/rtk_ranked_rumble_week_timer_controller.nut`

```
int weekNumber
int endTime
int state
string title
string timerFormat
```

<a id="RTKRankedSplitResetDialog_IsWaitUserInfo"></a>
### RTKRankedSplitResetDialog_IsWaitUserInfo

```
bool RTKRankedSplitResetDialog_IsWaitUserInfo(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/ranked_reset/rtk_ranked_split_reset_controller.nut`

<a id="RTKRankedSplitResetDialog_OnDestroy"></a>
### RTKRankedSplitResetDialog_OnDestroy

```
void RTKRankedSplitResetDialog_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/ranked_reset/rtk_ranked_split_reset_controller.nut`

<a id="RTKRankedSplitResetDialog_OnInitialize"></a>
### RTKRankedSplitResetDialog_OnInitialize

```
void RTKRankedSplitResetDialog_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/ranked_reset/rtk_ranked_split_reset_controller.nut`

<a id="RTKRankedSplitResetDialog_Properties"></a>
### RTKRankedSplitResetDialog_Properties

```
struct RTKRankedSplitResetDialog_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/ranked_reset/rtk_ranked_split_reset_controller.nut`

```
rtk_behavior acknowlegeButton
```

<a id="RTKRankedSplitResetDialog_SetWaitUserInfo"></a>
### RTKRankedSplitResetDialog_SetWaitUserInfo

```
void RTKRankedSplitResetDialog_SetWaitUserInfo(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/ranked_reset/rtk_ranked_split_reset_controller.nut`

<a id="RTKRankedSplitResetModel"></a>
### RTKRankedSplitResetModel

```
struct RTKRankedSplitResetModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/ranked_reset/rtk_ranked_split_reset_controller.nut`

```
RTKRankedBadgeModel& previousRank
RTKRankedBadgeModel& initialRank
string title
string header
string context
string disclaimer
bool isExistingRankPlayer
```

<a id="RTKRelativePin_OnVisualChange"></a>
### RTKRelativePin_OnVisualChange

```
void RTKRelativePin_OnVisualChange( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_relative_pin.nut`

<a id="RTKRelativePin_Properties"></a>
### RTKRelativePin_Properties

```
struct RTKRelativePin_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/rtk_relative_pin.nut`

```
vector pin
```

<a id="RTKRequeueSquadMember"></a>
### RTKRequeueSquadMember

```
struct RTKRequeueSquadMember
```
- kind script; VM CLIENT, UI; family rtk; struct; source `scripts/vscripts/rtk/menus/requeue/rtk_requeue_squad_status_controller.nut`

```
string name
int platformID
vector color
bool isPartyLeader
bool isDisabled
bool hasOptIn
bool isBot
```

<a id="RTKRequeueSquadStatus_InitMetaData"></a>
### RTKRequeueSquadStatus_InitMetaData

```
void RTKRequeueSquadStatus_InitMetaData( string behaviorType, string structType )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/requeue/rtk_requeue_squad_status_controller.nut`

<a id="RTKRequeueSquadStatus_OnDestroy"></a>
### RTKRequeueSquadStatus_OnDestroy

```
void RTKRequeueSquadStatus_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/requeue/rtk_requeue_squad_status_controller.nut`

<a id="RTKRequeueSquadStatus_OnInitialize"></a>
### RTKRequeueSquadStatus_OnInitialize

```
void RTKRequeueSquadStatus_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/requeue/rtk_requeue_squad_status_controller.nut`

<a id="RTKRequeueSquadStatus_Properties"></a>
### RTKRequeueSquadStatus_Properties

```
struct RTKRequeueSquadStatus_Properties
```
- kind script; VM CLIENT, UI; family rtk; struct; source `scripts/vscripts/rtk/menus/requeue/rtk_requeue_squad_status_controller.nut`

```
rtk_panel squadMembers
```

<a id="RTKRequeueSquadStatusModel"></a>
### RTKRequeueSquadStatusModel

```
struct RTKRequeueSquadStatusModel
```
- kind script; VM CLIENT, UI; family rtk; struct; source `scripts/vscripts/rtk/menus/requeue/rtk_requeue_squad_status_controller.nut`

```
bool isRequeueWithSquadEnabled
bool showSquadMembers
bool showPartyMembers
bool showUpNext
array<RTKRequeueSquadMember> squad
array<RTKRequeueSquadMember> party
string mapModeText
string matchmakingText
string timerText
```

<a id="RTKRewardInspectButton_OnInitialize"></a>
### RTKRewardInspectButton_OnInitialize

```
void RTKRewardInspectButton_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/buttons/rtk_reward_inspect_button.nut`

<a id="RTKRewardInspectButton_Properties"></a>
### RTKRewardInspectButton_Properties

```
struct RTKRewardInspectButton_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/buttons/rtk_reward_inspect_button.nut`

```
int flavGUID
int quantity
bool fromRankedLadder
```

<a id="RTKRewardTiersData"></a>
### RTKRewardTiersData

```
struct RTKRewardTiersData
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/rtk_apex_cup_overview.nut`

```
string tier
asset iconPath
bool showQuantity
int quantity
int level
bool isOwned
bool isCurrentTier
bool isTall
bool isRumble
int rarity
SettingsAssetGUID flavGUID
int badgeTier
```

<a id="RTKRewardTiersModel"></a>
### RTKRewardTiersModel

```
struct RTKRewardTiersModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/rtk_apex_cup_overview.nut`

```
array< RTKRewardTiersData > rewardList
```

<a id="RTKRuiAnimation_InitMetaData"></a>
### RTKRuiAnimation_InitMetaData

```
void RTKRuiAnimation_InitMetaData( string behaviorType, string structType )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_rui_animation.nut`

<a id="RTKRuiAnimation_OnDestroy"></a>
### RTKRuiAnimation_OnDestroy

```
void RTKRuiAnimation_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_rui_animation.nut`

<a id="RTKRuiAnimation_OnDrawEnd"></a>
### RTKRuiAnimation_OnDrawEnd

```
void RTKRuiAnimation_OnDrawEnd( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_rui_animation.nut`

<a id="RTKRuiAnimation_OnInitialize"></a>
### RTKRuiAnimation_OnInitialize

```
void RTKRuiAnimation_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_rui_animation.nut`

<a id="RTKRuiAnimation_Properties"></a>
### RTKRuiAnimation_Properties

```
struct RTKRuiAnimation_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/rtk_rui_animation.nut`

```
rtk_behavior ruiBehavior
array< asset > ruis = []
array< string > sounds = []
array< float > durations = []
bool writeStartTime = true
bool clearWhenFinished = true
bool invalidateVisualsOnDraw = false
bool isDone = false
```

<a id="RTKSeasonDataModel"></a>
### RTKSeasonDataModel

```
struct RTKSeasonDataModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/player_stats/rtk_stats_screen_controller.nut`

```
string label
string guid
```

<a id="RTKSeasonReputationProgressModel"></a>
### RTKSeasonReputationProgressModel

```
struct RTKSeasonReputationProgressModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/player_stats/rtk_stats_screen_controller.nut`

```
float progressFrac
string earnedXP
RTKBadgeModel& currentBadge
RTKBadgeModel& nextBadge
```

<a id="RTKSelectableButton_OnInitialize"></a>
### RTKSelectableButton_OnInitialize

```
void RTKSelectableButton_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_selectable_button.nut`

<a id="RTKSelectableButton_Properties"></a>
### RTKSelectableButton_Properties

```
struct RTKSelectableButton_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/rtk_selectable_button.nut`

```
int index
void functionref( int ) onSelectedFunc
void functionref( int ) onHighlightedFunc
void functionref( int ) onIdleFunc
rtk_panel activePanel
rtk_behavior buttonBehavior
bool selectOnHighlighted
bool useHighlightedState
bool isSelected
bool isHighlighted
bool IsIdle
int buttonState
```

<a id="RTKSelectableButton_SetHighlighted"></a>
### RTKSelectableButton_SetHighlighted

```
void RTKSelectableButton_SetHighlighted( rtk_behavior self, bool highlighted )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_selectable_button.nut`

<a id="RTKSelectableButton_SetIdle"></a>
### RTKSelectableButton_SetIdle

```
void RTKSelectableButton_SetIdle( rtk_behavior self, bool idle )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_selectable_button.nut`

<a id="RTKSelectableButton_SetOnHighlightedCallbackFunc"></a>
### RTKSelectableButton_SetOnHighlightedCallbackFunc

```
void RTKSelectableButton_SetOnHighlightedCallbackFunc( rtk_behavior self, void functionref( int ) onHighlightedCallback )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_selectable_button.nut`

<a id="RTKSelectableButton_SetOnIdleCallbackFunc"></a>
### RTKSelectableButton_SetOnIdleCallbackFunc

```
void RTKSelectableButton_SetOnIdleCallbackFunc( rtk_behavior self, void functionref( int ) onIdleCallback )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_selectable_button.nut`

<a id="RTKSelectableButton_SetOnSelectedCallbackFunc"></a>
### RTKSelectableButton_SetOnSelectedCallbackFunc

```
void RTKSelectableButton_SetOnSelectedCallbackFunc( rtk_behavior self, void functionref( int ) onSelectedCallback )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_selectable_button.nut`

<a id="RTKSelectableButton_SetOnSiblingIndexChangedCallbackFunc"></a>
### RTKSelectableButton_SetOnSiblingIndexChangedCallbackFunc

```
void RTKSelectableButton_SetOnSiblingIndexChangedCallbackFunc( rtk_panel panel, void functionref( int, int ) onSiblingIndexChangedCallback )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_selectable_button.nut`

<a id="RTKSelectableButton_SetSelected"></a>
### RTKSelectableButton_SetSelected

```
void RTKSelectableButton_SetSelected( rtk_behavior self, bool selected )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_selectable_button.nut`

<a id="RTKSelectableButton_UpdateIndex"></a>
### RTKSelectableButton_UpdateIndex

```
void RTKSelectableButton_UpdateIndex( rtk_behavior self, int index )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_selectable_button.nut`

<a id="RTKSelectableButtonContainer_OnInitialize"></a>
### RTKSelectableButtonContainer_OnInitialize

```
void RTKSelectableButtonContainer_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_selectable_button_container.nut`

<a id="RTKSelectableButtonContainer_Properties"></a>
### RTKSelectableButtonContainer_Properties

```
struct RTKSelectableButtonContainer_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/rtk_selectable_button_container.nut`

```
int initialButton = 0
```

<a id="RTKSelectableButtonContainer_UpdateSelectedButton"></a>
### RTKSelectableButtonContainer_UpdateSelectedButton

```
void RTKSelectableButtonContainer_UpdateSelectedButton( rtk_behavior self, int selectedIndex )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_selectable_button_container.nut`

<a id="RTKShowByInputMode_OnDestroy"></a>
### RTKShowByInputMode_OnDestroy

```
void RTKShowByInputMode_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_show_by_input_mode.nut`

<a id="RTKShowByInputMode_OnInitialize"></a>
### RTKShowByInputMode_OnInitialize

```
void RTKShowByInputMode_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_show_by_input_mode.nut`

<a id="RTKShowByInputMode_Properties"></a>
### RTKShowByInputMode_Properties

```
struct RTKShowByInputMode_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/rtk_show_by_input_mode.nut`

```
bool showIfController
bool showIfMKB
```

<a id="RTKSinglePanelContainer_InitMetaData"></a>
### RTKSinglePanelContainer_InitMetaData

```
void RTKSinglePanelContainer_InitMetaData( string behaviorType, string structType )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/layouts/rtk_single_panel_container.nut`

<a id="RTKSinglePanelContainer_OnInitialize"></a>
### RTKSinglePanelContainer_OnInitialize

```
void RTKSinglePanelContainer_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/layouts/rtk_single_panel_container.nut`

<a id="RTKSinglePanelContainer_OnLayout"></a>
### RTKSinglePanelContainer_OnLayout

```
void RTKSinglePanelContainer_OnLayout( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/layouts/rtk_single_panel_container.nut`

<a id="RTKSinglePanelContainer_Properties"></a>
### RTKSinglePanelContainer_Properties

```
struct RTKSinglePanelContainer_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/layouts/rtk_single_panel_container.nut`

```
float paddingTop = 0.0
float paddingBottom = 0.0
float paddingLeft = 0.0
float paddingRight = 0.0
bool hideWhenEmpty = false
```

<a id="RTKSlidingListInspect_IsInspectingItemList"></a>
### RTKSlidingListInspect_IsInspectingItemList

```
bool RTKSlidingListInspect_IsInspectingItemList( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/layouts/rtk_sliding_list_inspect_container.nut`

<a id="RTKSlidingListInspect_OnBlockListInspect"></a>
### RTKSlidingListInspect_OnBlockListInspect

```
void RTKSlidingListInspect_OnBlockListInspect( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/layouts/rtk_sliding_list_inspect_container.nut`

<a id="RTKSlidingListInspect_OnDestroy"></a>
### RTKSlidingListInspect_OnDestroy

```
void RTKSlidingListInspect_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/layouts/rtk_sliding_list_inspect_container.nut`

<a id="RTKSlidingListInspect_OnInitialize"></a>
### RTKSlidingListInspect_OnInitialize

```
void RTKSlidingListInspect_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/layouts/rtk_sliding_list_inspect_container.nut`

<a id="RTKSlidingListInspect_OnItemListInspect"></a>
### RTKSlidingListInspect_OnItemListInspect

```
void RTKSlidingListInspect_OnItemListInspect( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/layouts/rtk_sliding_list_inspect_container.nut`

<a id="RTKSlidingListInspect_OnKeyCodePressed"></a>
### RTKSlidingListInspect_OnKeyCodePressed

```
bool RTKSlidingListInspect_OnKeyCodePressed( rtk_behavior self, int code )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/layouts/rtk_sliding_list_inspect_container.nut`

<a id="RTKSlidingListInspect_Properties"></a>
### RTKSlidingListInspect_Properties

```
struct RTKSlidingListInspect_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/layouts/rtk_sliding_list_inspect_container.nut`

```
rtk_panel blockListPanel
rtk_panel itemListPanel
rtk_panel itemDetailPanel
rtk_behavior animatorBehavior
float offscreenPosition
float leftAnchorPosition
float rightAnchorPosition
void functionref() onItemListInspectStarted
void functionref() onItemListInspectFinished
void functionref() onBlockListInspectStarted
void functionref() onBlockListInspectFinished
void functionref() onBlockHover
void functionref() onItemHover
void functionref() onItemInspect
```

<a id="RTKSlidingListInspect_SetBlockListInspectInstant"></a>
### RTKSlidingListInspect_SetBlockListInspectInstant

```
void RTKSlidingListInspect_SetBlockListInspectInstant( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/layouts/rtk_sliding_list_inspect_container.nut`

<a id="RTKSlidingListInspect_SetItemListInspectInstant"></a>
### RTKSlidingListInspect_SetItemListInspectInstant

```
void RTKSlidingListInspect_SetItemListInspectInstant( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/layouts/rtk_sliding_list_inspect_container.nut`

<a id="RTKSound_InitMetaData"></a>
### RTKSound_InitMetaData

```
void RTKSound_InitMetaData( string behaviorType, string structType )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_sound.nut`

<a id="RTKSound_OnDestroy"></a>
### RTKSound_OnDestroy

```
void RTKSound_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_sound.nut`

<a id="RTKSound_OnUpdate"></a>
### RTKSound_OnUpdate

```
void RTKSound_OnUpdate( rtk_behavior self, float dt )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_sound.nut`

<a id="RTKSound_Properties"></a>
### RTKSound_Properties

```
struct RTKSound_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/rtk_sound.nut`

```
string sound = ""
bool play = false
float delay = 0
```

<a id="RTKSquadGladCardModel"></a>
### RTKSquadGladCardModel

```
struct RTKSquadGladCardModel
```
- kind script; VM CLIENT, UI; family rtk; struct; source `scripts/vscripts/rtk/menus/squad/rtk_squad_controller.nut`

```
string uid
string unspoofedUid
string eaid
string hardware
int team
string id = ""
string name = ""
bool canMute = false
bool isMuted = false
bool canViewProfile = false
bool canMutePing = false
bool isPingMuted = false
bool canReport = false
bool canBlock = false
bool canInvite = false
bool canSendFriendRequest = false
bool isConnected = true
bool isLocalPlayer = true
float volume = 100.0
string actionText = ""
bool isFriendly = false
```

<a id="RTKSquadGladCards_InitMetaData"></a>
### RTKSquadGladCards_InitMetaData

```
void RTKSquadGladCards_InitMetaData( string behaviorType, string structType )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/squad/rtk_squad_controller.nut`

<a id="RTKSquadGladCards_OnDestroy"></a>
### RTKSquadGladCards_OnDestroy

```
void RTKSquadGladCards_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/squad/rtk_squad_controller.nut`

<a id="RTKSquadGladCards_OnInitialize"></a>
### RTKSquadGladCards_OnInitialize

```
void RTKSquadGladCards_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/squad/rtk_squad_controller.nut`

<a id="RTKSquadGladCards_Properties"></a>
### RTKSquadGladCards_Properties

```
struct RTKSquadGladCards_Properties
```
- kind script; VM CLIENT, UI; family rtk; struct; source `scripts/vscripts/rtk/menus/squad/rtk_squad_controller.nut`

```
rtk_panel gladCardList
```

<a id="RTKSquadSummaryCardModel"></a>
### RTKSquadSummaryCardModel

```
struct RTKSquadSummaryCardModel
```
- kind script; VM CLIENT, UI; family rtk; struct; source `scripts/vscripts/rtk/menus/end_match_flow/rtk_death_screen_squad_summary.nut`

```
string playerName = ""
vector playerColor
string hardware
string platformIDString
array<RTKSquadSummaryCardStatModel> stats
string obfuscatedID
string uid
string unspoofedUID
string playerEAID
string actionText = ""
bool isLocalPlayer
bool canMute = false
bool isMuted = false
bool canViewProfile = false
bool canReport = false
bool canInvite = false
bool canSendFriendRequest = false
bool isConnected = true
string cardBadgeImage = ""
```

<a id="RTKSquadSummaryCardStatModel"></a>
### RTKSquadSummaryCardStatModel

```
struct RTKSquadSummaryCardStatModel
```
- kind script; VM CLIENT, UI; family rtk; struct; source `scripts/vscripts/rtk/menus/end_match_flow/rtk_death_screen_squad_summary.nut`

```
string title
string value
```

<a id="RTKSquadSummaryModel"></a>
### RTKSquadSummaryModel

```
struct RTKSquadSummaryModel
```
- kind script; VM CLIENT, UI; family rtk; struct; source `scripts/vscripts/rtk/menus/end_match_flow/rtk_death_screen_squad_summary.nut`

```
array<RTKSquadSummaryCardModel> cards
```

<a id="RTKStatsPanelModel"></a>
### RTKStatsPanelModel

```
struct RTKStatsPanelModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/player_stats/rtk_stats_screen_controller.nut`

```
array<RTKLabelValueModel> headerStats
array<RTKLabelValueModel> leftCircleStats
array<RTKLabelValueModel> rightCircleStats
array<RTKLabelValueModel> footerStats
string headerTooltipText
string leftCircleTooltipText
string rightCircleTooltipText
string leftFooterTooltipText
string rightFooterTooltipText
bool accountProgress
bool battlepassProgress
bool rankedProgress
bool seasonalLevelProgress
RTKAccountProgressModel& accountModel
RTKBattlepassProgressModel& battlepassModel
RTKRankedProgressModel& rankedModel
```

<a id="RTKStatsScreen_PreCacheData_Thread"></a>
### RTKStatsScreen_PreCacheData_Thread

```
void RTKStatsScreen_PreCacheData_Thread(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/player_stats/rtk_stats_screen_controller.nut`

<a id="RTKStatsScreenController_OnDestroy"></a>
### RTKStatsScreenController_OnDestroy

```
void RTKStatsScreenController_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/player_stats/rtk_stats_screen_controller.nut`

<a id="RTKStatsScreenController_OnInitialize"></a>
### RTKStatsScreenController_OnInitialize

```
void RTKStatsScreenController_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/player_stats/rtk_stats_screen_controller.nut`

<a id="RTKStatsScreenController_Properties"></a>
### RTKStatsScreenController_Properties

```
struct RTKStatsScreenController_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/player_stats/rtk_stats_screen_controller.nut`

```
int mode
string season
string seasonGUID
rtk_behavior leftButtonLabel
rtk_behavior leftButtonTooltip
rtk_behavior rightButtonLabel
rtk_behavior rightButtonTooltip
rtk_behavior leftDropDown
rtk_behavior rightDropDown
rtk_behavior leftPanelBindingRoot
rtk_behavior rightPanelBindingRoot
```

<a id="RTKStatsScreenModel"></a>
### RTKStatsScreenModel

```
struct RTKStatsScreenModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/player_stats/rtk_stats_screen_controller.nut`

```
string profile
array<RTKSeasonDataModel> modeOptions
array<RTKSeasonDataModel> seasonOptions
bool rightButtonInteractive = true
RTKStatsPanelModel& leftPanelModel
RTKStatsPanelModel& rightPanelModel
int maxAccountLevel
int maxAccountTier
int currentAccountLevel
int currentTier
```

<a id="RTKStore_CreateOfferButtonModel"></a>
### RTKStore_CreateOfferButtonModel

```
RTKOfferButtonModel RTKStore_CreateOfferButtonModel( GRXScriptOffer offer )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/buttons/rtk_offer_button.nut`

<a id="RTKStore_GetGridItemType"></a>
### RTKStore_GetGridItemType

```
int RTKStore_GetGridItemType(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/buttons/rtk_offer_set_button.nut`

<a id="RTKStore_GetOfferFromIndex"></a>
### RTKStore_GetOfferFromIndex

```
GRXScriptOffer RTKStore_GetOfferFromIndex( int index )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/store/rtk_store_item_shop.nut`

<a id="RTKStore_GetSectionFromOffers"></a>
### RTKStore_GetSectionFromOffers

```
RTKStoreSectionModel RTKStore_GetSectionFromOffers( array<GRXScriptOffer> offers )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/store/rtk_store_item_shop.nut`

<a id="RTKStore_GetSelectedOfferSet"></a>
### RTKStore_GetSelectedOfferSet

```
int RTKStore_GetSelectedOfferSet(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/buttons/rtk_offer_set_button.nut`

<a id="RTKStore_InspectOffer"></a>
### RTKStore_InspectOffer

```
void RTKStore_InspectOffer( int offerIndex, int slotIndex )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/store/rtk_store_item_shop.nut`

<a id="RTKStore_InspectOffer_SaveTelemetryData"></a>
### RTKStore_InspectOffer_SaveTelemetryData

```
void RTKStore_InspectOffer_SaveTelemetryData( GRXScriptOffer offer, int slotIndex )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/store/rtk_store_item_shop.nut`

<a id="RTKStore_OpenInspectPage"></a>
### RTKStore_OpenInspectPage

```
void RTKStore_OpenInspectPage( ItemFlavor item, GRXScriptOffer offer )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/store/rtk_store_item_shop.nut`

<a id="RTKStore_PopulateOfferArtifactSetButtonModel"></a>
### RTKStore_PopulateOfferArtifactSetButtonModel

```
bool RTKStore_PopulateOfferArtifactSetButtonModel( RTKOfferButtonModel offerSetButtonModel, int setIndex )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/buttons/rtk_offer_set_button.nut`

<a id="RTKStore_PopulateOfferUniversalSetButtonModel"></a>
### RTKStore_PopulateOfferUniversalSetButtonModel

```
bool RTKStore_PopulateOfferUniversalSetButtonModel( RTKOfferButtonModel offerSetButtonModel, int selectedSetIndex )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/buttons/rtk_offer_set_button.nut`

<a id="RTKStore_PopulateOfferWeaponSetButtonModel"></a>
### RTKStore_PopulateOfferWeaponSetButtonModel

```
bool RTKStore_PopulateOfferWeaponSetButtonModel( RTKOfferButtonModel offerSetButtonModel, int selectedSetIndex )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/buttons/rtk_offer_set_button.nut`

<a id="RTKStore_RegisterOffer"></a>
### RTKStore_RegisterOffer

```
int RTKStore_RegisterOffer( GRXScriptOffer offer )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/store/rtk_store_item_shop.nut`

<a id="RTKStore_SetOverrideStartingSection"></a>
### RTKStore_SetOverrideStartingSection

```
void RTKStore_SetOverrideStartingSection( string panelName = "" )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/store/rtk_store_item_shop.nut`

<a id="RTKStore_SetStartingSection"></a>
### RTKStore_SetStartingSection

```
void RTKStore_SetStartingSection( string sectionName, int startingPage, string panelName = "" )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/store/rtk_store_item_shop.nut`

<a id="RTKStoreGridItem_OnInitialize"></a>
### RTKStoreGridItem_OnInitialize

```
void RTKStoreGridItem_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/store/rtk_store_item_shop.nut`

<a id="RTKStoreGridItem_Properties"></a>
### RTKStoreGridItem_Properties

```
struct RTKStoreGridItem_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/store/rtk_store_item_shop.nut`

```
int gridItemType
rtk_behavior gridContainerElement
```

<a id="RTKStoreGridItem_SetItemSize"></a>
### RTKStoreGridItem_SetItemSize

```
void RTKStoreGridItem_SetItemSize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/store/rtk_store_item_shop.nut`

<a id="RTKStoreGridItemModel"></a>
### RTKStoreGridItemModel

```
struct RTKStoreGridItemModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/store/rtk_store_item_shop.nut`

```
int slotIndex
int gridItemType
asset mainImage
string mainText
string subText
string miscText1
string miscText2
string miscText3
bool miscBool
string telemetryId
string bindingPath = " "
int offerIndex = -1
string imageRef
int rarity
bool newPriceShow
string discount
vector priceColor
vector newPriceColor
bool isOnlyGiftable
bool locked
asset sourceIcon
bool isAddOn
bool isBaseItem
int setItemIndex
string setItemLevel
asset legendIcon
asset finishIcon
asset trailIcon
array<RTKAutoCrossfaderImageModel> crossfaderImages
asset binkRef
int endTime = -1
bool isWishlistEnabled
```

<a id="RTKStoreGridSection_OnInitialize"></a>
### RTKStoreGridSection_OnInitialize

```
void RTKStoreGridSection_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/store/rtk_store_item_shop.nut`

<a id="RTKStoreGridSection_Properties"></a>
### RTKStoreGridSection_Properties

```
struct RTKStoreGridSection_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/store/rtk_store_item_shop.nut`

```
string sectionName
rtk_behavior paginationBehavior
rtk_behavior paginationAnimBehavior
```

<a id="RTKStoreItemShop_OnDestroy"></a>
### RTKStoreItemShop_OnDestroy

```
void RTKStoreItemShop_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/store/rtk_store_item_shop.nut`

<a id="RTKStoreItemShop_OnInitialize"></a>
### RTKStoreItemShop_OnInitialize

```
void RTKStoreItemShop_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/store/rtk_store_item_shop.nut`

<a id="RTKStoreItemShop_Properties"></a>
### RTKStoreItemShop_Properties

```
struct RTKStoreItemShop_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/store/rtk_store_item_shop.nut`

```
rtk_behavior paginationBehavior
rtk_behavior paginationAnimBehavior
rtk_behavior backgroundImageFader
rtk_panel contentPanel
rtk_behavior moreInfoButton
```

<a id="RTKStoreModel"></a>
### RTKStoreModel

```
struct RTKStoreModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/store/rtk_store_item_shop.nut`

```
array<RTKStoreSectionModel> sections
string prevSection
string nextSection
int startPageIndex
bool showMoreInfoButton
```

<a id="RTKStoreSectionModel"></a>
### RTKStoreSectionModel

```
struct RTKStoreSectionModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/store/rtk_store_item_shop.nut`

```
int sectionEnum = -1
int sectionId = 0
string sectionName
string sectionPINId = ""
string sectionCurrency
string sectionCount
int endTime
int secondaryEndTime
string endTimeFormat = " "
string secondaryEndTimeFormat = " "
int startPageIndex
array<RTKStoreGridItemModel> itemsArray
asset bgAsset = DEFAULT_BG_ASSET
vector bgTint = <1.0, 1.0, 1.0>
bool sectionVisible
int totalOffers
bool forceHideNav
bool showWishlistButton
```

<a id="RTKStruct_GetDataIndex"></a>
### RTKStruct_GetDataIndex

```
int RTKStruct_GetDataIndex( rtk_struct properties, int defaultIndex )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_utility.nut`

<a id="RTKStruct_GetOrCreateEmptyStruct"></a>
### RTKStruct_GetOrCreateEmptyStruct

```
rtk_struct RTKStruct_GetOrCreateEmptyStruct( rtk_struct props, string propertyName )
```
- kind script; VM CLIENT, UI; family rtk; source `scripts/vscripts/rtk/_rtk_data_model.nut`

<a id="RTKStruct_GetOrCreateScriptArrayOfStructs"></a>
### RTKStruct_GetOrCreateScriptArrayOfStructs

```
rtk_array RTKStruct_GetOrCreateScriptArrayOfStructs( rtk_struct props, string propertyName, string structTypeName )
```
- kind script; VM CLIENT, UI; family rtk; source `scripts/vscripts/rtk/_rtk_data_model.nut`

<a id="RTKStruct_GetOrCreateScriptStruct"></a>
### RTKStruct_GetOrCreateScriptStruct

```
rtk_struct RTKStruct_GetOrCreateScriptStruct( rtk_struct props, string propertyName, string structTypeName )
```
- kind script; VM CLIENT, UI; family rtk; source `scripts/vscripts/rtk/_rtk_data_model.nut`

<a id="RTKSummaryBreakdownRowModel"></a>
### RTKSummaryBreakdownRowModel

```
struct RTKSummaryBreakdownRowModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/rtk_gamemode_apex_cups.nut`

```
int index
string leftText
string rightText
string textArgs
```

<a id="RTKSweepstakesFlowModel"></a>
### RTKSweepstakesFlowModel

```
struct RTKSweepstakesFlowModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/events/rtk_event_shop_sweepstakes_flow.nut`

```
int flow
string titleText
asset image
int purchaseCount
int purchaseLimit
int availablePurchases
int price
int tokenCount
int totalEntries
asset prizeImage
bool canPurchaseTokens
```

<a id="RTKSweepstakesFlowPanel_OnDestroy"></a>
### RTKSweepstakesFlowPanel_OnDestroy

```
void RTKSweepstakesFlowPanel_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/rtk_event_shop_sweepstakes_flow.nut`

<a id="RTKSweepstakesFlowPanel_OnInitialize"></a>
### RTKSweepstakesFlowPanel_OnInitialize

```
void RTKSweepstakesFlowPanel_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/rtk_event_shop_sweepstakes_flow.nut`

<a id="RTKSweepstakesFlowPanel_Properties"></a>
### RTKSweepstakesFlowPanel_Properties

```
struct RTKSweepstakesFlowPanel_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/events/rtk_event_shop_sweepstakes_flow.nut`

```
rtk_panel tokenSelectorClose
rtk_panel tokenSelectorAgreeToRules
rtk_panel tokenSelectorLinkToRules
rtk_panel confirmEntryBack
rtk_panel confirmEntryButton
rtk_panel doneCloseButton
rtk_behavior multiItemSelector
```

<a id="RTKSweepstakesRulesModel"></a>
### RTKSweepstakesRulesModel

```
struct RTKSweepstakesRulesModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/events/rtk_event_shop_sweepstakes_rules.nut`

```
asset image
array<string> texts
```

<a id="RTKSweepstakesRulesPanel_OnDestroy"></a>
### RTKSweepstakesRulesPanel_OnDestroy

```
void RTKSweepstakesRulesPanel_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/rtk_event_shop_sweepstakes_rules.nut`

<a id="RTKSweepstakesRulesPanel_OnInitialize"></a>
### RTKSweepstakesRulesPanel_OnInitialize

```
void RTKSweepstakesRulesPanel_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/events/rtk_event_shop_sweepstakes_rules.nut`

<a id="RTKSweepstakesRulesPanel_Properties"></a>
### RTKSweepstakesRulesPanel_Properties

```
struct RTKSweepstakesRulesPanel_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/events/rtk_event_shop_sweepstakes_rules.nut`

```
rtk_behavior closeButton
rtk_behavior linkToRulesButton
```

<a id="RTKTabbedModal_InitTabbedModal"></a>
### RTKTabbedModal_InitTabbedModal

```
void RTKTabbedModal_InitTabbedModal( var newMenuArg )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/dialogs/rtk_tabbed_modal_controller.nut`

<a id="RTKTabbedModal_OnDestroy"></a>
### RTKTabbedModal_OnDestroy

```
void RTKTabbedModal_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/dialogs/rtk_tabbed_modal_controller.nut`

<a id="RTKTabbedModal_OnInitialize"></a>
### RTKTabbedModal_OnInitialize

```
void RTKTabbedModal_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/dialogs/rtk_tabbed_modal_controller.nut`

<a id="RTKTabbedModal_Properties"></a>
### RTKTabbedModal_Properties

```
struct RTKTabbedModal_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/dialogs/rtk_tabbed_modal_controller.nut`

<a id="RTKTabbedModalModel"></a>
### RTKTabbedModalModel

```
struct RTKTabbedModalModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/dialogs/rtk_tabbed_modal_controller.nut`

```
int tabType
```

<a id="RTKTabButton_InitProps"></a>
### RTKTabButton_InitProps

```
void RTKTabButton_InitProps( rtk_behavior self, int index, bool selected, void functionref( int ) pressedHandler )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_tab_button.nut`

<a id="RTKTabButton_OnInitialize"></a>
### RTKTabButton_OnInitialize

```
void RTKTabButton_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_tab_button.nut`

<a id="RTKTabButton_Properties"></a>
### RTKTabButton_Properties

```
struct RTKTabButton_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/rtk_tab_button.nut`

```
int index
void functionref( int ) onPressedFunc
rtk_panel activePanel
rtk_panel inactivePanel
rtk_behavior buttonBehavior
```

<a id="RTKTabButton_SetSelected"></a>
### RTKTabButton_SetSelected

```
void RTKTabButton_SetSelected( rtk_behavior self, bool selected )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_tab_button.nut`

<a id="RTKTabController_GetCurrentTabIndex"></a>
### RTKTabController_GetCurrentTabIndex

```
int RTKTabController_GetCurrentTabIndex( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_tab_controller.nut`

<a id="RTKTabController_GetFirstActiveTabIndex"></a>
### RTKTabController_GetFirstActiveTabIndex

```
int RTKTabController_GetFirstActiveTabIndex( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_tab_controller.nut`

<a id="RTKTabController_GetRouteUrlForTab"></a>
### RTKTabController_GetRouteUrlForTab

```
string RTKTabController_GetRouteUrlForTab( rtk_behavior self, int tabIndex )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_tab_controller.nut`

<a id="RTKTabController_GetTabContentPanel"></a>
### RTKTabController_GetTabContentPanel

```
rtk_panel ornull RTKTabController_GetTabContentPanel( rtk_behavior self, int tabIndex )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_tab_controller.nut`

<a id="RTKTabController_GetTabCount"></a>
### RTKTabController_GetTabCount

```
int RTKTabController_GetTabCount( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_tab_controller.nut`

<a id="RTKTabController_GetTabIndexByName"></a>
### RTKTabController_GetTabIndexByName

```
int RTKTabController_GetTabIndexByName( rtk_behavior self, string tabName )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_tab_controller.nut`

<a id="RTKTabController_IsTabIndexActive"></a>
### RTKTabController_IsTabIndexActive

```
bool RTKTabController_IsTabIndexActive( rtk_behavior self, int tabIndex )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_tab_controller.nut`

<a id="RTKTabController_NextTab"></a>
### RTKTabController_NextTab

```
void RTKTabController_NextTab( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_tab_controller.nut`

<a id="RTKTabController_OnDestroy"></a>
### RTKTabController_OnDestroy

```
void RTKTabController_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_tab_controller.nut`

<a id="RTKTabController_OnInitialize"></a>
### RTKTabController_OnInitialize

```
void RTKTabController_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_tab_controller.nut`

<a id="RTKTabController_OnTabButtonClick"></a>
### RTKTabController_OnTabButtonClick

```
void RTKTabController_OnTabButtonClick( rtk_behavior self, int tabIndex, bool userDriven = false, bool reportCurrent = true )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_tab_controller.nut`

<a id="RTKTabController_PrevTab"></a>
### RTKTabController_PrevTab

```
void RTKTabController_PrevTab( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_tab_controller.nut`

<a id="RTKTabController_Properties"></a>
### RTKTabController_Properties

```
struct RTKTabController_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/rtk_tab_controller.nut`

```
array< RTKTabControllerEntry > tabs
int initialTab = 0
```

<a id="RTKTabController_SetTabChangedCallback"></a>
### RTKTabController_SetTabChangedCallback

```
void RTKTabController_SetTabChangedCallback( rtk_behavior self, void functionref( rtk_behavior, int ) onTabChanged )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_tab_controller.nut`

<a id="RTKTabControllerEntry"></a>
### RTKTabControllerEntry

```
struct RTKTabControllerEntry
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/rtk_tab_controller.nut`

```
bool tabIsActive = true
rtk_behavior tabButton
rtk_panel tabContent
string tabName
bool routeNavigationEdge = true
string routeDestinationUrl = ""
string routeSourceUrl = ""
string routeActionName = ""
```

<a id="RTKTierModalInfo"></a>
### RTKTierModalInfo

```
struct RTKTierModalInfo
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/events/rtk_event_shop_controller.nut`

```
asset icon
string text
bool isCustomSize
```

<a id="RTKTimer_AddOnFinishListener"></a>
### RTKTimer_AddOnFinishListener

```
int RTKTimer_AddOnFinishListener( rtk_behavior self, void functionref() clickHandler )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/components/rtk_timer_component.nut`

<a id="RTKTimer_OnUpdate"></a>
### RTKTimer_OnUpdate

```
void RTKTimer_OnUpdate( rtk_behavior self, float deltaTime )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/components/rtk_timer_component.nut`

<a id="RTKTimer_Properties"></a>
### RTKTimer_Properties

```
struct RTKTimer_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/components/rtk_timer_component.nut`

```
int endTime
int remainingTime
bool deactivateOnFinish = true
void functionref( ) onFinish
```

<a id="RTKTimer_RemoveOnFinishListener"></a>
### RTKTimer_RemoveOnFinishListener

```
void RTKTimer_RemoveOnFinishListener( rtk_behavior self, int HandlerID )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/components/rtk_timer_component.nut`

<a id="RTKTimer_Reset"></a>
### RTKTimer_Reset

```
void RTKTimer_Reset( rtk_behavior self, int endTime )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/components/rtk_timer_component.nut`

<a id="RTKTutorialOverlay_Activate"></a>
### RTKTutorialOverlay_Activate

```
void RTKTutorialOverlay_Activate( int id, var vguiTarget, int anchorToTarget, void functionref() onValidInputHandle )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/tutorial_overlay/rtk_tutorial_overlay_controller.nut`

<a id="RTKTutorialOverlay_Deactivate"></a>
### RTKTutorialOverlay_Deactivate

```
void RTKTutorialOverlay_Deactivate( int id )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/tutorial_overlay/rtk_tutorial_overlay_controller.nut`

<a id="RTKTutorialOverlay_InitMetaData"></a>
### RTKTutorialOverlay_InitMetaData

```
void RTKTutorialOverlay_InitMetaData( string behaviorType, string structType )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/tutorial_overlay/rtk_tutorial_overlay_controller.nut`

<a id="RTKTutorialOverlay_IsActive"></a>
### RTKTutorialOverlay_IsActive

```
bool RTKTutorialOverlay_IsActive(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/tutorial_overlay/rtk_tutorial_overlay_controller.nut`

<a id="RTKTutorialOverlay_OnDestroy"></a>
### RTKTutorialOverlay_OnDestroy

```
void RTKTutorialOverlay_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/tutorial_overlay/rtk_tutorial_overlay_controller.nut`

<a id="RTKTutorialOverlay_OnInitialize"></a>
### RTKTutorialOverlay_OnInitialize

```
void RTKTutorialOverlay_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/tutorial_overlay/rtk_tutorial_overlay_controller.nut`

<a id="RTKTutorialOverlayModel"></a>
### RTKTutorialOverlayModel

```
struct RTKTutorialOverlayModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/tutorial_overlay/rtk_tutorial_overlay_controller.nut`

```
string titleText
string bodyText
vector position
int anchor
vector targetTopLeft
vector targetBottomRight
float targetWidth
float screenWidth
float screenHeight
```

<a id="RTKTweenStagger_AddOnFinishListener"></a>
### RTKTweenStagger_AddOnFinishListener

```
int RTKTweenStagger_AddOnFinishListener( rtk_behavior self, void functionref() handler )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_tween_stagger.nut`

<a id="RTKTweenStagger_OnEnable"></a>
### RTKTweenStagger_OnEnable

```
void RTKTweenStagger_OnEnable( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_tween_stagger.nut`

<a id="RTKTweenStagger_OnUpdate"></a>
### RTKTweenStagger_OnUpdate

```
void RTKTweenStagger_OnUpdate( rtk_behavior self, float dt )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/common/rtk_tween_stagger.nut`

<a id="RTKTweenStagger_Properties"></a>
### RTKTweenStagger_Properties

```
struct RTKTweenStagger_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/rtk_tween_stagger.nut`

```
float delay = 0.1
float startDelay = 0.0
string animationName = " "
bool isRecursive = false
bool useMaxTweenTime = true
bool onlyOnForwardNav = true
bool initTweensOnEnable = false
void functionref( ) onFinish = null
```

<a id="RTKTweenStaggerChild_Properties"></a>
### RTKTweenStaggerChild_Properties

```
struct RTKTweenStaggerChild_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/common/rtk_tween_stagger.nut`

```
float delay = 0
```

<a id="RTKUniversalMeleeInspectScreen_InspectOffer"></a>
### RTKUniversalMeleeInspectScreen_InspectOffer

```
void RTKUniversalMeleeInspectScreen_InspectOffer( GRXScriptOffer offer )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/inspect/rtk_universal_melee_inspect_controller.nut`

<a id="RTKUniversalMeleeInspectScreen_OnDestroy"></a>
### RTKUniversalMeleeInspectScreen_OnDestroy

```
void RTKUniversalMeleeInspectScreen_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/inspect/rtk_universal_melee_inspect_controller.nut`

<a id="RTKUniversalMeleeInspectScreen_OnInitialize"></a>
### RTKUniversalMeleeInspectScreen_OnInitialize

```
void RTKUniversalMeleeInspectScreen_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/inspect/rtk_universal_melee_inspect_controller.nut`

<a id="RTKUniversalMeleeInspectScreen_Properties"></a>
### RTKUniversalMeleeInspectScreen_Properties

```
struct RTKUniversalMeleeInspectScreen_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/inspect/rtk_universal_melee_inspect_controller.nut`

```
rtk_behavior universalMeleeInspectBehavior
```

<a id="RTKUpgradeArmorCoreModel"></a>
### RTKUpgradeArmorCoreModel

```
struct RTKUpgradeArmorCoreModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/legend_upgrades/components/rtk_legend_upgrades_armor_core_controller.nut`

```
int upgradeTier = 0
```

<a id="RTKUpgradeCoreChoiceModel"></a>
### RTKUpgradeCoreChoiceModel

```
struct RTKUpgradeCoreChoiceModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/legend_upgrades/components/rtk_legend_upgrades_tree_controller.nut`

```
string title
string shortDesc
string desc
asset icon
int state
int quality = 1
bool isSelectable
bool isLocked
```

<a id="RTKViewPacksInventoryButton_OnDestroy"></a>
### RTKViewPacksInventoryButton_OnDestroy

```
void RTKViewPacksInventoryButton_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/bonus_meter/rtk_view_packs_inventory_button.nut`

<a id="RTKViewPacksInventoryButton_OnInitialize"></a>
### RTKViewPacksInventoryButton_OnInitialize

```
void RTKViewPacksInventoryButton_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/bonus_meter/rtk_view_packs_inventory_button.nut`

<a id="RTKViewPacksInventoryButton_OpenPacksInventory"></a>
### RTKViewPacksInventoryButton_OpenPacksInventory

```
void RTKViewPacksInventoryButton_OpenPacksInventory( var button )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/bonus_meter/rtk_view_packs_inventory_button.nut`

<a id="RTKViewPacksInventoryButton_Properties"></a>
### RTKViewPacksInventoryButton_Properties

```
struct RTKViewPacksInventoryButton_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/bonus_meter/rtk_view_packs_inventory_button.nut`

```
rtk_behavior buttonBehavior
```

<a id="RTKViewPacksInventoryButtonInfo"></a>
### RTKViewPacksInventoryButtonInfo

```
struct RTKViewPacksInventoryButtonInfo
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/bonus_meter/rtk_view_packs_inventory_button.nut`

```
bool hasBonusMeterActive
bool hasBonusMeterComplete
int endTime
int totalPacks
int currentRewardProgress
int totalPacksToEarnReward
asset rewardIconAsset = $""
int quality
bool isOwned
bool isBonusActiveAndNotCompleted
string rewardProgress
```

<a id="RTKWalletCoinsPurchasePanel_OnDestroy"></a>
### RTKWalletCoinsPurchasePanel_OnDestroy

```
void RTKWalletCoinsPurchasePanel_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/dialogs/wallet/components/rtk_wallet_coins_purchase_controller.nut`

<a id="RTKWalletCoinsPurchasePanel_OnInitialize"></a>
### RTKWalletCoinsPurchasePanel_OnInitialize

```
void RTKWalletCoinsPurchasePanel_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/dialogs/wallet/components/rtk_wallet_coins_purchase_controller.nut`

<a id="RTKWalletCoinsPurchasePanel_Properties"></a>
### RTKWalletCoinsPurchasePanel_Properties

```
struct RTKWalletCoinsPurchasePanel_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/dialogs/wallet/components/rtk_wallet_coins_purchase_controller.nut`

```
int currencyType
```

<a id="RTKWalletInventoryPanel_OnDestroy"></a>
### RTKWalletInventoryPanel_OnDestroy

```
void RTKWalletInventoryPanel_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/dialogs/wallet/components/rtk_wallet_inventory_controller.nut`

<a id="RTKWalletInventoryPanel_OnInitialize"></a>
### RTKWalletInventoryPanel_OnInitialize

```
void RTKWalletInventoryPanel_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/dialogs/wallet/components/rtk_wallet_inventory_controller.nut`

<a id="RTKWeaponLoreScreen_InitMetaData"></a>
### RTKWeaponLoreScreen_InitMetaData

```
void RTKWeaponLoreScreen_InitMetaData( string behaviorType, string structType )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/lore/rtk_weapon_lore_screen_controller.nut`

<a id="RTKWeaponLoreScreen_OnDestroy"></a>
### RTKWeaponLoreScreen_OnDestroy

```
void RTKWeaponLoreScreen_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/lore/rtk_weapon_lore_screen_controller.nut`

<a id="RTKWeaponLoreScreen_OnInitialize"></a>
### RTKWeaponLoreScreen_OnInitialize

```
void RTKWeaponLoreScreen_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/lore/rtk_weapon_lore_screen_controller.nut`

<a id="RTKWeaponLoreScreen_Properties"></a>
### RTKWeaponLoreScreen_Properties

```
struct RTKWeaponLoreScreen_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/lore/rtk_weapon_lore_screen_controller.nut`

```
rtk_behavior stopCamera
```

<a id="RTKWeaponMasteryLevel_OnInitialize"></a>
### RTKWeaponMasteryLevel_OnInitialize

```
void RTKWeaponMasteryLevel_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/mastery/weapons/rtk_weapon_mastery_level_controller.nut`

<a id="RTKWeaponMasteryOverall"></a>
### RTKWeaponMasteryOverall

```
struct RTKWeaponMasteryOverall
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/mastery/weapons/rtk_weapon_mastery_screen_controller.nut`

```
int level = 0
```

<a id="RTKWeaponMasteryScreen_InitializeDataModel"></a>
### RTKWeaponMasteryScreen_InitializeDataModel

```
void RTKWeaponMasteryScreen_InitializeDataModel(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/mastery/weapons/rtk_weapon_mastery_screen_controller.nut`

<a id="RTKWeaponMasteryScreen_OnDestroy"></a>
### RTKWeaponMasteryScreen_OnDestroy

```
void RTKWeaponMasteryScreen_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/mastery/weapons/rtk_weapon_mastery_screen_controller.nut`

<a id="RTKWeaponMasteryScreen_OnInitialize"></a>
### RTKWeaponMasteryScreen_OnInitialize

```
void RTKWeaponMasteryScreen_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/mastery/weapons/rtk_weapon_mastery_screen_controller.nut`

<a id="RTKWeaponMasteryScreen_Properties"></a>
### RTKWeaponMasteryScreen_Properties

```
struct RTKWeaponMasteryScreen_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/mastery/weapons/rtk_weapon_mastery_screen_controller.nut`

```
rtk_behavior trialButton
```

<a id="RTKWeaponMasteryScreenLevelRange"></a>
### RTKWeaponMasteryScreenLevelRange

```
struct RTKWeaponMasteryScreenLevelRange
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/mastery/weapons/rtk_weapon_mastery_screen_controller.nut`

```
float progress = 0.0
int startLevel = 0
int endLevel = 0
bool isLast = false
int currentLevel = 0
float currentLevelFrac = 0.0
int xpToNextlevel = 0
bool showLargeXpNotch = false
```

<a id="RTKWeaponMasteryTrialsScreen_OnDestroy"></a>
### RTKWeaponMasteryTrialsScreen_OnDestroy

```
void RTKWeaponMasteryTrialsScreen_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/mastery/weapons/rtk_weapon_mastery_trials_screen_controller.nut`

<a id="RTKWeaponMasteryTrialsScreen_OnEnable"></a>
### RTKWeaponMasteryTrialsScreen_OnEnable

```
void RTKWeaponMasteryTrialsScreen_OnEnable( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/mastery/weapons/rtk_weapon_mastery_trials_screen_controller.nut`

<a id="RTKWeaponMasteryTrialsScreen_OnInitialize"></a>
### RTKWeaponMasteryTrialsScreen_OnInitialize

```
void RTKWeaponMasteryTrialsScreen_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/mastery/weapons/rtk_weapon_mastery_trials_screen_controller.nut`

<a id="RTKWeaponMasteryTrialsScreen_Properties"></a>
### RTKWeaponMasteryTrialsScreen_Properties

```
struct RTKWeaponMasteryTrialsScreen_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/mastery/weapons/rtk_weapon_mastery_trials_screen_controller.nut`

```
rtk_behavior pagination
```

<a id="RTKWeaponMasteryTrialsScreen_SetWeapon"></a>
### RTKWeaponMasteryTrialsScreen_SetWeapon

```
void RTKWeaponMasteryTrialsScreen_SetWeapon( string weaponId )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/mastery/weapons/rtk_weapon_mastery_trials_screen_controller.nut`

<a id="RTKWeaponOverallModel"></a>
### RTKWeaponOverallModel

```
struct RTKWeaponOverallModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/mastery/weapons/rtk_weapon_mastery_screen_controller.nut`

```
string weaponId
string name = ""
asset icon = $""
int level = 0
int xp = 0
float progress = 0.0
int totalTrials = 0
int trialsCompleted = 0
int trialsUnlocked = 0
int nextTrialUnlockedAt = 0
bool unlockedAllTrials = false
bool completedAllTrials = false
int version = 0
```

<a id="RTKWeaponPlayground_OnDestroy"></a>
### RTKWeaponPlayground_OnDestroy

```
void RTKWeaponPlayground_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/weapon_playground/rtk_weapon_playground_controller.nut`

<a id="RTKWeaponPlayground_OnInitialize"></a>
### RTKWeaponPlayground_OnInitialize

```
void RTKWeaponPlayground_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/weapon_playground/rtk_weapon_playground_controller.nut`

<a id="RTKWeaponPlayground_Properties"></a>
### RTKWeaponPlayground_Properties

```
struct RTKWeaponPlayground_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/weapon_playground/rtk_weapon_playground_controller.nut`

```
rtk_panel weaponAttachmentPanel
rtk_behavior resetButton
rtk_panel akimboSelectionList
rtk_behavior akimboContainerButton
rtk_behavior akimboEmptyButton
rtk_behavior akimboOnButton
rtk_panel energizedSelectionList
rtk_behavior energizedContainerButton
rtk_behavior energizedOffButton
rtk_behavior energizedOnButton
```

<a id="RTKWeaponPlaygroundAkimboButtonData"></a>
### RTKWeaponPlaygroundAkimboButtonData

```
struct RTKWeaponPlaygroundAkimboButtonData
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/weapon_playground/rtk_weapon_playground_controller.nut`

```
string name
string subTitle
string description
asset icon
```

<a id="RTKWeaponPlaygroundAkimboData"></a>
### RTKWeaponPlaygroundAkimboData

```
struct RTKWeaponPlaygroundAkimboData
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/weapon_playground/rtk_weapon_playground_controller.nut`

```
bool hasAkimbo
RTKWeaponPlaygroundAkimboButtonData& akimboOn
RTKWeaponPlaygroundAkimboButtonData& akimboOff
RTKWeaponPlaygroundAkimboButtonData& activeData
```

<a id="RTKWeaponPlaygroundAmmoTypeData"></a>
### RTKWeaponPlaygroundAmmoTypeData

```
struct RTKWeaponPlaygroundAmmoTypeData
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/weapon_playground/rtk_weapon_playground_controller.nut`

```
string name
string description
int ammoType
int secondaryAmmoType
bool isCrateWeapon
```

<a id="RTKWeaponPlaygroundAttachmentCategoryData"></a>
### RTKWeaponPlaygroundAttachmentCategoryData

```
struct RTKWeaponPlaygroundAttachmentCategoryData
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/weapon_playground/rtk_weapon_playground_controller.nut`

```
array< RTKWeaponPlaygroundAttachmentData > attachments
RTKWeaponPlaygroundAttachmentData& activeAttachment
RTKWeaponPlaygroundAttachmentData& equippedAttachment
string ref
```

<a id="RTKWeaponPlaygroundAttachmentData"></a>
### RTKWeaponPlaygroundAttachmentData

```
struct RTKWeaponPlaygroundAttachmentData
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/weapon_playground/rtk_weapon_playground_controller.nut`

```
string name
string description
string subTitle
string actionText
asset icon
asset contextIcon
int tier
int buttonTier
string ref
```

<a id="RTKWeaponPlaygroundData"></a>
### RTKWeaponPlaygroundData

```
struct RTKWeaponPlaygroundData
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/weapon_playground/rtk_weapon_playground_controller.nut`

```
string weaponName
array<string> tags
int optimalRange
RTKWeaponPlaygroundFireModeData& fireModeData
RTKWeaponPlaygroundAmmoTypeData& ammoTypeData
array< RTKWeaponPlaygroundAttachmentCategoryData > attachmentCategories
RTKWeaponPlaygroundAkimboData& akimboData
RTKWeaponPlaygroundEnergizedData& energizedData
array< RTKWeaponPlaygroundMainStatData > mainStatsData
array< RTKWeaponPlaygroundSecondaryStatData > secondaryStatsData
array< RTKWeaponPlaygroundExtraStatData > extraStatsData
```

<a id="RTKWeaponPlaygroundEnergizedButtonData"></a>
### RTKWeaponPlaygroundEnergizedButtonData

```
struct RTKWeaponPlaygroundEnergizedButtonData
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/weapon_playground/rtk_weapon_playground_controller.nut`

```
string name
string subTitle
string description
asset icon
```

<a id="RTKWeaponPlaygroundEnergizedData"></a>
### RTKWeaponPlaygroundEnergizedData

```
struct RTKWeaponPlaygroundEnergizedData
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/weapon_playground/rtk_weapon_playground_controller.nut`

```
bool hasEnergized
bool isEnergizedActive
bool hasSelection = true
RTKWeaponPlaygroundEnergizedButtonData& energizedOn
RTKWeaponPlaygroundEnergizedButtonData& energizedOff
RTKWeaponPlaygroundEnergizedButtonData& activeData
```

<a id="RTKWeaponPlaygroundExtraStatData"></a>
### RTKWeaponPlaygroundExtraStatData

```
struct RTKWeaponPlaygroundExtraStatData
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/weapon_playground/rtk_weapon_playground_controller.nut`

```
string name
bool isStatImproved
```

<a id="RTKWeaponPlaygroundFireModeData"></a>
### RTKWeaponPlaygroundFireModeData

```
struct RTKWeaponPlaygroundFireModeData
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/weapon_playground/rtk_weapon_playground_controller.nut`

```
string fireModes
bool hasToggleableFireMode
```

<a id="RTKWeaponPlaygroundMainStatData"></a>
### RTKWeaponPlaygroundMainStatData

```
struct RTKWeaponPlaygroundMainStatData
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/weapon_playground/rtk_weapon_playground_controller.nut`

```
string name
string description
float previousVal
float value
bool isHighlighted
bool showDecimal
RTKWeaponPlaygroundStatTooltip& tooltip
```

<a id="RTKWeaponPlaygroundSecondaryStatData"></a>
### RTKWeaponPlaygroundSecondaryStatData

```
struct RTKWeaponPlaygroundSecondaryStatData
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/weapon_playground/rtk_weapon_playground_controller.nut`

```
string name
string unitShortLocKey
float previousVal
float linearPreviousVal
float newVal
float linearNewVal
bool showDecimal
bool isNegative
RTKWeaponPlaygroundStatTooltip& tooltip
```

<a id="RTKWeaponPlaygroundStatTooltip"></a>
### RTKWeaponPlaygroundStatTooltip

```
struct RTKWeaponPlaygroundStatTooltip
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/weapon_playground/rtk_weapon_playground_controller.nut`

```
string name
string description
```

<a id="RTKWeaponStatsModel"></a>
### RTKWeaponStatsModel

```
struct RTKWeaponStatsModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/mastery/weapons/rtk_weapon_mastery_screen_controller.nut`

```
int kills
int hits
int shots
float accuracy
int damageDone
int headshots
int knocks
```

<a id="RTKWeaponTrialCelebrationCard_OnDestroy"></a>
### RTKWeaponTrialCelebrationCard_OnDestroy

```
void RTKWeaponTrialCelebrationCard_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/post_game/weapons/rtk_weapon_trial_celebration_card.nut`

<a id="RTKWeaponTrialCelebrationCard_OnInitialize"></a>
### RTKWeaponTrialCelebrationCard_OnInitialize

```
void RTKWeaponTrialCelebrationCard_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/post_game/weapons/rtk_weapon_trial_celebration_card.nut`

<a id="RTKWeaponTrialCelebrationCard_Properties"></a>
### RTKWeaponTrialCelebrationCard_Properties

```
struct RTKWeaponTrialCelebrationCard_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/post_game/weapons/rtk_weapon_trial_celebration_card.nut`

```
rtk_panel rewardButtonsContainer
```

<a id="RTKWeaponTrialCelebrationHeaderData"></a>
### RTKWeaponTrialCelebrationHeaderData

```
struct RTKWeaponTrialCelebrationHeaderData
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/post_game/weapons/rtk_postgame_weapon_trial_celebrations_controller.nut`

```
string weaponName
string celebrationType
```

<a id="RTKWeaponTrialCelebrationRuiArgs"></a>
### RTKWeaponTrialCelebrationRuiArgs

```
struct RTKWeaponTrialCelebrationRuiArgs
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/post_game/weapons/rtk_postgame_weapon_trial_celebrations_controller.nut`

```
asset weaponIcon
string weaponName
string weaponLevel
float startTime
```

<a id="RTKWeaponTrialWeaponIconData"></a>
### RTKWeaponTrialWeaponIconData

```
struct RTKWeaponTrialWeaponIconData
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/post_game/weapons/rtk_postgame_weapon_trial_celebrations_controller.nut`

```
asset icon = $""
string weaponName
```

<a id="RTKWishlistButtonData"></a>
### RTKWishlistButtonData

```
struct RTKWishlistButtonData
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/wishlist/rtk_wishlist_menu_controller.nut`

```
string text
string subText
bool isVisible = true
bool isInteractive = true
bool isLoading
```

<a id="RTKWishlistData"></a>
### RTKWishlistData

```
struct RTKWishlistData
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/wishlist/rtk_wishlist_menu_controller.nut`

```
string title
string subtitle
string disclaimer
array<RTKWishlistItemData> weaponData
array<RTKWishlistItemData> characterData
RTKWishlistButtonData& activateButton
RTKWishlistButtonData& editButton
int state = eWishlistFrontState.INACTIVE
int freeEdits
```

<a id="RTKWishlistDialog_OnDestroy"></a>
### RTKWishlistDialog_OnDestroy

```
void RTKWishlistDialog_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/wishlist/rtk_wishlist_dialog_controller.nut`

<a id="RTKWishlistDialog_OnInitialize"></a>
### RTKWishlistDialog_OnInitialize

```
void RTKWishlistDialog_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/wishlist/rtk_wishlist_dialog_controller.nut`

<a id="RTKWishlistDialog_Properties"></a>
### RTKWishlistDialog_Properties

```
struct RTKWishlistDialog_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/wishlist/rtk_wishlist_dialog_controller.nut`

```
rtk_behavior rightButton
rtk_behavior leftButton
```

<a id="RTKWishlistDialogModel"></a>
### RTKWishlistDialogModel

```
struct RTKWishlistDialogModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/wishlist/rtk_wishlist_dialog_controller.nut`

```
string title
string subtitle
string disclaimer
array<RTKWishlistItemData> weaponData
array<RTKWishlistItemData> characterData
RTKWishlistButtonData& rightButton
RTKWishlistButtonData& leftButton
int state = -1
```

<a id="RTKWishlistItemData"></a>
### RTKWishlistItemData

```
struct RTKWishlistItemData
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/wishlist/rtk_wishlist_menu_controller.nut`

```
int guid = -1
string completePercentage
asset image
string name
bool isSelected
bool isOwned = true
bool isDisabled
bool isSlotLocked
bool hasInput = true
bool hasWarningText
RTKWishlistTooltipData& tooltip
```

<a id="RTKWishlistMenu_GetAllCharacterWishlistData"></a>
### RTKWishlistMenu_GetAllCharacterWishlistData

```
array<RTKWishlistItemData> RTKWishlistMenu_GetAllCharacterWishlistData( Wishlist wishlist )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/wishlist/rtk_wishlist_menu_controller.nut`

<a id="RTKWishlistMenu_GetCharacterData"></a>
### RTKWishlistMenu_GetCharacterData

```
RTKWishlistItemData RTKWishlistMenu_GetCharacterData( ItemFlavor flav, bool hasInput, int ornull rarity )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/wishlist/rtk_wishlist_menu_controller.nut`

<a id="RTKWishlistMenu_GetEmptyWishlistItemData"></a>
### RTKWishlistMenu_GetEmptyWishlistItemData

```
RTKWishlistItemData RTKWishlistMenu_GetEmptyWishlistItemData( bool isSlotLocked )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/wishlist/rtk_wishlist_menu_controller.nut`

<a id="RTKWishlistMenu_GetWeaponData"></a>
### RTKWishlistMenu_GetWeaponData

```
RTKWishlistItemData RTKWishlistMenu_GetWeaponData( ItemFlavor flav, bool hasInput, int ornull rarity )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/wishlist/rtk_wishlist_menu_controller.nut`

<a id="RTKWishlistMenu_OnDestroy"></a>
### RTKWishlistMenu_OnDestroy

```
void RTKWishlistMenu_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/wishlist/rtk_wishlist_menu_controller.nut`

<a id="RTKWishlistMenu_OnInitialize"></a>
### RTKWishlistMenu_OnInitialize

```
void RTKWishlistMenu_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/wishlist/rtk_wishlist_menu_controller.nut`

<a id="RTKWishlistMenu_Properties"></a>
### RTKWishlistMenu_Properties

```
struct RTKWishlistMenu_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/wishlist/rtk_wishlist_menu_controller.nut`

```
rtk_behavior editButton
rtk_behavior activateButton
rtk_behavior wishlistInfoButton
rtk_behavior characterGridListBinder
rtk_behavior weaponGridListBinder
```

<a id="RTKWishlistMenu_SetButtonsLoading"></a>
### RTKWishlistMenu_SetButtonsLoading

```
void RTKWishlistMenu_SetButtonsLoading(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/wishlist/rtk_wishlist_menu_controller.nut`

<a id="RTKWishlistMenuModel"></a>
### RTKWishlistMenuModel

```
struct RTKWishlistMenuModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/wishlist/rtk_wishlist_menu_controller.nut`

```
RTKWishlistData& wishlistData
array<RTKWishlistItemData> weaponData
array<RTKWishlistItemData> characterData
```

<a id="RTKWishlistTooltipData"></a>
### RTKWishlistTooltipData

```
struct RTKWishlistTooltipData
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/wishlist/rtk_wishlist_menu_controller.nut`

```
array<int> collectedPercentage
```

<a id="RTKWishlistWidget_OnDestroy"></a>
### RTKWishlistWidget_OnDestroy

```
void RTKWishlistWidget_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/wishlist/rtk_wishlist_widget_controller.nut`

<a id="RTKWishlistWidget_OnInitialize"></a>
### RTKWishlistWidget_OnInitialize

```
void RTKWishlistWidget_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/wishlist/rtk_wishlist_widget_controller.nut`

<a id="RTKWishlistWidget_Properties"></a>
### RTKWishlistWidget_Properties

```
struct RTKWishlistWidget_Properties
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/wishlist/rtk_wishlist_widget_controller.nut`

```
rtk_behavior buttonBehavior
```

<a id="RTKWishlistWidget_SetPackSelected"></a>
### RTKWishlistWidget_SetPackSelected

```
void RTKWishlistWidget_SetPackSelected( int packGUID, int quantity )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/wishlist/rtk_wishlist_widget_controller.nut`

<a id="RTKWishlistWidgetModel"></a>
### RTKWishlistWidgetModel

```
struct RTKWishlistWidgetModel
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/wishlist/rtk_wishlist_widget_controller.nut`

```
bool active
bool isPackUpgradable
int state = eWishlistWidgetState.INACTIVE
string bodyMessage
array<RTKWishlistItemData> weaponData
array<RTKWishlistItemData> characterData
```

<a id="RULES_COUNT"></a>
### RULES_COUNT

```
const int RULES_COUNT = 5
```
- kind script; VM UI; family rtk; const; source `scripts/vscripts/rtk/menus/rumble_ranked_v2/rtk_ranked_rumble_overview_controller.nut`

<a id="ShouldShowGiftingFooter"></a>
### ShouldShowGiftingFooter

```
bool ShouldShowGiftingFooter(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/store/rtk_store_item_shop.nut`

<a id="SingleMatchInfo"></a>
### SingleMatchInfo

```
struct SingleMatchInfo
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/menus/rumble_ranked_v2/rtk_ranked_rumble_top_matches_controller.nut`

```
RankLadderPointsBreakdown breakdown
int score
bool isReplaced
int matchIndex
```

<a id="SPECIAL_OFFERS_MORE_INFO"></a>
### SPECIAL_OFFERS_MORE_INFO

```
const string SPECIAL_OFFERS_MORE_INFO = " "
```
- kind script; VM UI; family rtk; const; source `scripts/vscripts/rtk/menus/store/rtk_store_item_shop.nut`

<a id="StoreTelemetry_SaveDeepLink"></a>
### StoreTelemetry_SaveDeepLink

```
void StoreTelemetry_SaveDeepLink( string link )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/store/rtk_store_item_shop.nut`

<a id="StoreTelemetry_SendOferPageViewEvent"></a>
### StoreTelemetry_SendOferPageViewEvent

```
void StoreTelemetry_SendOferPageViewEvent(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/store/rtk_store_item_shop.nut`

<a id="TestScoreBar"></a>
### TestScoreBar

```
void TestScoreBar( int startScore = 370, int endScore = 450 )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/rumble_ranked_v2/ranked_info_controller.nut`

<a id="TryOpenWishlistOpenPackDialog"></a>
### TryOpenWishlistOpenPackDialog

```
bool TryOpenWishlistOpenPackDialog( int packGUID, int packOpenQuantity )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/wishlist/rtk_wishlist_dialog_controller.nut`

<a id="UI_CloseCupInfoDialog"></a>
### UI_CloseCupInfoDialog

```
void UI_CloseCupInfoDialog(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/rtk_cup_info_dialog.nut`

<a id="UI_OpenCupInfoDialog"></a>
### UI_OpenCupInfoDialog

```
void UI_OpenCupInfoDialog(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/game_modes/apex_cups/rtk_cup_info_dialog.nut`

<a id="UI_RTKTabbedModal_GetCurrentTabType"></a>
### UI_RTKTabbedModal_GetCurrentTabType

```
int UI_RTKTabbedModal_GetCurrentTabType(  )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/dialogs/rtk_tabbed_modal_controller.nut`

<a id="UI_RTKTabbedModal_Open"></a>
### UI_RTKTabbedModal_Open

```
void UI_RTKTabbedModal_Open( string dialogTitle, string dialogMessage, array<int> tabsTypes, array<string> tabsTitles, int initialTabIndex = 0, void functionref() onOpenCallback = null, void functionref() onCloseCallback = null )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/dialogs/rtk_tabbed_modal_controller.nut`

<a id="UICallback_RequeueSquadStatus_UpdateSquadMembers"></a>
### UICallback_RequeueSquadStatus_UpdateSquadMembers

```
void UICallback_RequeueSquadStatus_UpdateSquadMembers( string path )
```
- kind script; VM CLIENT; family rtk; source `scripts/vscripts/rtk/menus/requeue/rtk_requeue_squad_status_controller.nut`

<a id="UICallback_RTKBlockSquadMate"></a>
### UICallback_RTKBlockSquadMate

```
void UICallback_RTKBlockSquadMate( string path, int index )
```
- kind script; VM CLIENT; family rtk; source `scripts/vscripts/rtk/menus/squad/rtk_squad_controller.nut`

<a id="UICallback_RTKPopulateSquadGladCards"></a>
### UICallback_RTKPopulateSquadGladCards

```
void UICallback_RTKPopulateSquadGladCards( string path )
```
- kind script; VM CLIENT; family rtk; source `scripts/vscripts/rtk/menus/squad/rtk_squad_controller.nut`

<a id="UICallback_RTKToggleMutePings"></a>
### UICallback_RTKToggleMutePings

```
void UICallback_RTKToggleMutePings( string path, int index )
```
- kind script; VM CLIENT; family rtk; source `scripts/vscripts/rtk/menus/squad/rtk_squad_controller.nut`

<a id="UIToClient_AllLootTick_Sequence"></a>
### UIToClient_AllLootTick_Sequence

```
void UIToClient_AllLootTick_Sequence( int packFlavGUID )
```
- kind script; VM CLIENT; family rtk; source `scripts/vscripts/rtk/menus/mass_pack_opening/rtk_mass_pack_opening_controller.nut`

<a id="UIToClient_MassLootCeremony_DeleteGlobalAnimationEventsTokenize"></a>
### UIToClient_MassLootCeremony_DeleteGlobalAnimationEventsTokenize

```
void UIToClient_MassLootCeremony_DeleteGlobalAnimationEventsTokenize(  )
```
- kind script; VM CLIENT; family rtk; source `scripts/vscripts/rtk/menus/mass_pack_opening/rtk_mass_pack_opening_controller.nut`

<a id="UIToClient_MassLootCeremony_SetGlobalAnimationEventsTokenize"></a>
### UIToClient_MassLootCeremony_SetGlobalAnimationEventsTokenize

```
void UIToClient_MassLootCeremony_SetGlobalAnimationEventsTokenize(  )
```
- kind script; VM CLIENT; family rtk; source `scripts/vscripts/rtk/menus/mass_pack_opening/rtk_mass_pack_opening_controller.nut`

<a id="UIToClient_MassLootCeremonyExit"></a>
### UIToClient_MassLootCeremonyExit

```
void UIToClient_MassLootCeremonyExit(  )
```
- kind script; VM CLIENT; family rtk; source `scripts/vscripts/rtk/menus/mass_pack_opening/rtk_mass_pack_opening_controller.nut`

<a id="UIToClient_SetPlayerVolume"></a>
### UIToClient_SetPlayerVolume

```
void UIToClient_SetPlayerVolume( string uid, int hardware, float volume )
```
- kind script; VM CLIENT; family rtk; source `scripts/vscripts/rtk/menus/squad/rtk_squad_controller.nut`

<a id="WalletInventoryPanelItems"></a>
### WalletInventoryPanelItems

```
struct WalletInventoryPanelItems
```
- kind script; VM UI; family rtk; struct; source `scripts/vscripts/rtk/dialogs/wallet/components/rtk_wallet_inventory_controller.nut`

```
array<CurrencyDescriptionData> itemsArray
string escrowInfo
string escrowBalance
```

<a id="WeaponMastery_OpenMasteryTutorial"></a>
### WeaponMastery_OpenMasteryTutorial

```
void WeaponMastery_OpenMasteryTutorial( var button )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/mastery/weapons/rtk_weapon_mastery_trials_screen_controller.nut`

<a id="WISHLIST_TUTORIAL_INFO"></a>
### WISHLIST_TUTORIAL_INFO

```
const string WISHLIST_TUTORIAL_INFO = " "
```
- kind script; VM UI; family rtk; const; source `scripts/vscripts/rtk/menus/wishlist/rtk_wishlist_menu_controller.nut`

<a id="WishlistDialog_SetLoading"></a>
### WishlistDialog_SetLoading

```
void WishlistDialog_SetLoading( bool isLoading )
```
- kind script; VM UI; family rtk; source `scripts/vscripts/rtk/menus/wishlist/rtk_wishlist_dialog_controller.nut`
