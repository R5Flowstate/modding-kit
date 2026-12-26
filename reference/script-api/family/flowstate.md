# S30 script API reference

## Family: Flowstate (213 entries)

<a id="_Flowstate_ChatBroadcast"></a>
### _Flowstate_ChatBroadcast

```
void _Flowstate_ChatBroadcast( string text, vector color )
```
- kind native; VM SERVER; family Flowstate; source `src/vscript/mod_script_natives.cpp`

<a id="_Flowstate_ChatClientSetHook"></a>
### _Flowstate_ChatClientSetHook

```
void _Flowstate_ChatClientSetHook( bool enabled )
```
- kind native; VM CLIENT; family Flowstate; source `src/core_s30/mods/mod_script_natives.cpp`

<a id="_Flowstate_ChatClientSetResult"></a>
### _Flowstate_ChatClientSetResult

```
void _Flowstate_ChatClientSetResult( bool blocked, string text )
```
- kind native; VM CLIENT; family Flowstate; source `src/core_s30/mods/mod_script_natives.cpp`

<a id="_Flowstate_ChatColorByte"></a>
### _Flowstate_ChatColorByte

```
int _Flowstate_ChatColorByte( float value )
```
- kind script; VM CLIENT; family Flowstate; source `scripts/vscripts/sh_flowstate_chat.gnut`

<a id="_Flowstate_ChatCommandArgs"></a>
### _Flowstate_ChatCommandArgs

```
array< string > _Flowstate_ChatCommandArgs(  )
```
- kind native; VM SERVER; family Flowstate; source `src/vscript/mod_script_natives.cpp`

<a id="_Flowstate_ChatCommandIndex"></a>
### _Flowstate_ChatCommandIndex

```
int _Flowstate_ChatCommandIndex( string name )
```
- kind script; VM SERVER; family Flowstate; source `scripts/vscripts/sh_flowstate_chat.gnut`

<a id="_Flowstate_ChatPrint"></a>
### _Flowstate_ChatPrint

```
bool _Flowstate_ChatPrint( entity player, string text, vector color )
```
- kind native; VM SERVER; family Flowstate; source `src/vscript/mod_script_natives.cpp`

<a id="_Flowstate_ChatRegisterCommand"></a>
### _Flowstate_ChatRegisterCommand

```
bool _Flowstate_ChatRegisterCommand( string name, string help )
```
- kind native; VM SERVER; family Flowstate; source `src/vscript/mod_script_natives.cpp`

<a id="_Flowstate_ChatSendAs"></a>
### _Flowstate_ChatSendAs

```
bool _Flowstate_ChatSendAs( entity sender, string text, bool isTeam )
```
- kind native; VM SERVER; family Flowstate; source `src/vscript/mod_script_natives.cpp`

<a id="_Flowstate_ChatSetMessageHook"></a>
### _Flowstate_ChatSetMessageHook

```
void _Flowstate_ChatSetMessageHook( bool enabled )
```
- kind native; VM SERVER; family Flowstate; source `src/vscript/mod_script_natives.cpp`

<a id="_Flowstate_ChatSetResult"></a>
### _Flowstate_ChatSetResult

```
void _Flowstate_ChatSetResult( bool blocked, string text )
```
- kind native; VM SERVER; family Flowstate; source `src/vscript/mod_script_natives.cpp`

<a id="_Flowstate_ChatWrite"></a>
### _Flowstate_ChatWrite

```
void _Flowstate_ChatWrite( string text, int r, int g, int b )
```
- kind native; VM CLIENT; family Flowstate; source `src/core_s30/mods/mod_script_natives.cpp`

<a id="_Flowstate_ClientPrint"></a>
### _Flowstate_ClientPrint

```
bool _Flowstate_ClientPrint( entity player, string text )
```
- kind native; VM SERVER; family Flowstate; source `src/vscript/mod_script_natives.cpp`

<a id="_Flowstate_ConCommandArgs"></a>
### _Flowstate_ConCommandArgs

```
array< string > _Flowstate_ConCommandArgs(  )
```
- kind native; VM SERVER, CLIENT, UI; family Flowstate; source `src/core_s30/mods/mod_script_natives.cpp`

<a id="_Flowstate_ConCommandRegister"></a>
### _Flowstate_ConCommandRegister

```
bool _Flowstate_ConCommandRegister( string name, string help )
```
- kind native; VM SERVER, CLIENT, UI; family Flowstate; source `src/core_s30/mods/mod_script_natives.cpp`

<a id="_Flowstate_CopyArgs"></a>
### _Flowstate_CopyArgs

```
array<string> _Flowstate_CopyArgs( array<string> src )
```
- kind script; VM SERVER; family Flowstate; source `scripts/vscripts/sh_flowstate_api.gnut`

<a id="_Flowstate_EncodeInto"></a>
### _Flowstate_EncodeInto

```
void _Flowstate_EncodeInto( var value, int depth )
```
- kind script; VM SERVER, CLIENT, UI; family Flowstate; source `scripts/vscripts/sh_flowstate_api.gnut`

<a id="_Flowstate_EncodePart"></a>
### _Flowstate_EncodePart

```
void _Flowstate_EncodePart( string part )
```
- kind script; VM SERVER, CLIENT, UI; family Flowstate; source `scripts/vscripts/sh_flowstate_api.gnut`

<a id="_Flowstate_FileIsFolder"></a>
### _Flowstate_FileIsFolder

```
bool _Flowstate_FileIsFolder( string modId, string path )
```
- kind native; VM SERVER, CLIENT, UI; family Flowstate; source `src/core_s30/mods/mod_script_natives.cpp`

<a id="_Flowstate_FileSize"></a>
### _Flowstate_FileSize

```
int _Flowstate_FileSize( string modId, string path )
```
- kind native; VM SERVER, CLIENT, UI; family Flowstate; source `src/core_s30/mods/mod_script_natives.cpp`

<a id="_Flowstate_FileSpaceRemaining"></a>
### _Flowstate_FileSpaceRemaining

```
int _Flowstate_FileSpaceRemaining( string modId )
```
- kind native; VM SERVER, CLIENT, UI; family Flowstate; source `src/core_s30/mods/mod_script_natives.cpp`

<a id="_Flowstate_FloatText"></a>
### _Flowstate_FloatText

```
string _Flowstate_FloatText( float f )
```
- kind script; VM SERVER, CLIENT, UI; family Flowstate; source `scripts/vscripts/sh_flowstate_api.gnut`

<a id="_Flowstate_GetModSettings"></a>
### _Flowstate_GetModSettings

```
array< string > _Flowstate_GetModSettings(  )
```
- kind native; VM UI; family Flowstate; source `src/core_s30/mods/mod_script_natives.cpp`

<a id="_Flowstate_IsDedicated"></a>
### _Flowstate_IsDedicated

```
bool _Flowstate_IsDedicated(  )
```
- kind native; VM SERVER; family Flowstate; source `src/vscript/mod_script_natives.cpp`

<a id="_Flowstate_JoinParts"></a>
### _Flowstate_JoinParts

```
string _Flowstate_JoinParts( array<string> parts )
```
- kind script; VM SERVER, CLIENT, UI; family Flowstate; source `scripts/vscripts/sh_flowstate_api.gnut`

<a id="_Flowstate_JsonClose"></a>
### _Flowstate_JsonClose

```
void _Flowstate_JsonClose( int handle )
```
- kind native; VM SERVER, CLIENT, UI; family Flowstate; source `src/core_s30/mods/mod_script_natives.cpp`

<a id="_Flowstate_JsonNext"></a>
### _Flowstate_JsonNext

```
array< string > _Flowstate_JsonNext( int handle )
```
- kind native; VM SERVER, CLIENT, UI; family Flowstate; source `src/core_s30/mods/mod_script_natives.cpp`

<a id="_Flowstate_JsonOpen"></a>
### _Flowstate_JsonOpen

```
int _Flowstate_JsonOpen( string text )
```
- kind native; VM SERVER, CLIENT, UI; family Flowstate; source `src/core_s30/mods/mod_script_natives.cpp`

<a id="_Flowstate_JsonQuote"></a>
### _Flowstate_JsonQuote

```
string _Flowstate_JsonQuote( string text )
```
- kind native; VM SERVER, CLIENT, UI; family Flowstate; source `src/core_s30/mods/mod_script_natives.cpp`

<a id="_Flowstate_LoadMods"></a>
### _Flowstate_LoadMods

```
array<FlowstateModInfo> _Flowstate_LoadMods(  )
```
- kind script; VM SERVER, CLIENT, UI; family Flowstate; source `scripts/vscripts/sh_flowstate_api.gnut`
- Mod list

<a id="_Flowstate_Log"></a>
### _Flowstate_Log

```
void _Flowstate_Log( string text )
```
- kind native; VM SERVER, CLIENT, UI; family Flowstate; source `src/core_s30/mods/mod_script_natives.cpp`

<a id="_Flowstate_ModsEpoch"></a>
### _Flowstate_ModsEpoch

```
int _Flowstate_ModsEpoch(  )
```
- kind native; VM SERVER, CLIENT, UI; family Flowstate; source `src/core_s30/mods/mod_script_natives.cpp`

<a id="_Flowstate_ModSettings_AddRow"></a>
### _Flowstate_ModSettings_AddRow

```
void _Flowstate_ModSettings_AddRow( string modId, string conVar, string label, string type, float minValue, float maxValue, float step, string options )
```
- kind script; VM UI; family Flowstate; source `scripts/vscripts/sh_flowstate_api.gnut`

<a id="_Flowstate_ModSettings_OwnedBy"></a>
### _Flowstate_ModSettings_OwnedBy

```
string _Flowstate_ModSettings_OwnedBy( string conVar )
```
- kind native; VM CLIENT, UI; family Flowstate; source `src/core_s30/mods/mod_script_natives.cpp`

<a id="_Flowstate_ModSettings_TextOk"></a>
### _Flowstate_ModSettings_TextOk

```
bool _Flowstate_ModSettings_TextOk( string text, int maxLen, bool allowEmpty = false )
```
- kind script; VM UI; family Flowstate; source `scripts/vscripts/sh_flowstate_api.gnut`

<a id="_Flowstate_ModSettings_ToFloat"></a>
### _Flowstate_ModSettings_ToFloat

```
float _Flowstate_ModSettings_ToFloat( string text, float fallback )
```
- kind script; VM UI; family Flowstate; source `scripts/vscripts/sh_flowstate_api.gnut`

<a id="_Flowstate_ModSettingWatch_Loop"></a>
### _Flowstate_ModSettingWatch_Loop

```
void _Flowstate_ModSettingWatch_Loop(  )
```
- kind script; VM CLIENT, UI; family Flowstate; source `scripts/vscripts/sh_flowstate_api.gnut`

<a id="_Flowstate_ModSettingWatch_Tick"></a>
### _Flowstate_ModSettingWatch_Tick

```
void _Flowstate_ModSettingWatch_Tick(  )
```
- kind script; VM CLIENT, UI; family Flowstate; source `scripts/vscripts/sh_flowstate_api.gnut`

<a id="_Flowstate_NotifyClientCommand"></a>
### _Flowstate_NotifyClientCommand

```
void _Flowstate_NotifyClientCommand( entity player, array<string> args )
```
- kind script; VM SERVER; family Flowstate; source `scripts/vscripts/sh_flowstate_api.gnut`
- args holds the command name then its arguments; each observer gets a copy. Bridge-internal commands are skipped and args are never logged.

<a id="_Flowstate_PollTimeoutThread"></a>
### _Flowstate_PollTimeoutThread

```
void _Flowstate_PollTimeoutThread( entity player, int pollId, float duration )
```
- kind script; VM SERVER; family Flowstate; source `scripts/vscripts/sh_flowstate_ui.gnut`

<a id="_Flowstate_SortPairs"></a>
### _Flowstate_SortPairs

```
array<table> _Flowstate_SortPairs( array<table> pairs )
```
- kind script; VM SERVER, CLIENT, UI; family Flowstate; source `scripts/vscripts/sh_flowstate_api.gnut`

<a id="_Flowstate_SplitFields"></a>
### _Flowstate_SplitFields

```
array<string> _Flowstate_SplitFields( string text, string separator )
```
- kind script; VM UI; family Flowstate; source `scripts/vscripts/sh_flowstate_api.gnut`
- split() drops empty fields, and most settings have some.

<a id="_Flowstate_UiAddItem"></a>
### _Flowstate_UiAddItem

```
void _Flowstate_UiAddItem( string kind, string id, string title, string text, float duration )
```
- kind script; VM CLIENT; family Flowstate; source `scripts/vscripts/sh_flowstate_ui.gnut`

<a id="_Flowstate_UiAnswerPoll"></a>
### _Flowstate_UiAnswerPoll

```
void _Flowstate_UiAnswerPoll( entity player, int pollId, int option )
```
- kind script; VM SERVER; family Flowstate; source `scripts/vscripts/sh_flowstate_ui.gnut`

<a id="_Flowstate_UiBase"></a>
### _Flowstate_UiBase

```
table _Flowstate_UiBase( string kind )
```
- kind script; VM SERVER; family Flowstate; source `scripts/vscripts/sh_flowstate_ui.gnut`

<a id="_Flowstate_UiChatVote"></a>
### _Flowstate_UiChatVote

```
void _Flowstate_UiChatVote( entity player, array<string> args )
```
- kind script; VM SERVER; family Flowstate; source `scripts/vscripts/sh_flowstate_ui.gnut`

<a id="_Flowstate_UiClampColor"></a>
### _Flowstate_UiClampColor

```
vector _Flowstate_UiClampColor( vector color )
```
- kind script; VM SERVER, CLIENT, UI; family Flowstate; source `scripts/vscripts/sh_flowstate_ui.gnut`

<a id="_Flowstate_UiClearPollState"></a>
### _Flowstate_UiClearPollState

```
void _Flowstate_UiClearPollState( entity player )
```
- kind script; VM SERVER; family Flowstate; source `scripts/vscripts/sh_flowstate_ui.gnut`

<a id="_Flowstate_UiClearStatus"></a>
### _Flowstate_UiClearStatus

```
void _Flowstate_UiClearStatus( string id )
```
- kind script; VM CLIENT; family Flowstate; source `scripts/vscripts/sh_flowstate_ui.gnut`

<a id="_Flowstate_UiDestroyAllItems"></a>
### _Flowstate_UiDestroyAllItems

```
void _Flowstate_UiDestroyAllItems(  )
```
- kind script; VM CLIENT; family Flowstate; source `scripts/vscripts/sh_flowstate_ui.gnut`

<a id="_Flowstate_UiDestroyItem"></a>
### _Flowstate_UiDestroyItem

```
void _Flowstate_UiDestroyItem( table item )
```
- kind script; VM CLIENT; family Flowstate; source `scripts/vscripts/sh_flowstate_ui.gnut`

<a id="_Flowstate_UiDurationOk"></a>
### _Flowstate_UiDurationOk

```
bool _Flowstate_UiDurationOk( float duration )
```
- kind script; VM SERVER, CLIENT, UI; family Flowstate; source `scripts/vscripts/sh_flowstate_ui.gnut`

<a id="_Flowstate_UiEndPoll"></a>
### _Flowstate_UiEndPoll

```
void _Flowstate_UiEndPoll(  )
```
- kind script; VM CLIENT; family Flowstate; source `scripts/vscripts/sh_flowstate_ui.gnut`

<a id="_Flowstate_UiEnsureThread"></a>
### _Flowstate_UiEnsureThread

```
void _Flowstate_UiEnsureThread(  )
```
- kind script; VM CLIENT; family Flowstate; source `scripts/vscripts/sh_flowstate_ui.gnut`

<a id="_Flowstate_UiFieldDurOk"></a>
### _Flowstate_UiFieldDurOk

```
bool _Flowstate_UiFieldDurOk( table msg )
```
- kind script; VM CLIENT; family Flowstate; source `scripts/vscripts/sh_flowstate_ui.gnut`

<a id="_Flowstate_UiFieldStrOk"></a>
### _Flowstate_UiFieldStrOk

```
bool _Flowstate_UiFieldStrOk( table msg, string key, int maxLen )
```
- kind script; VM CLIENT; family Flowstate; source `scripts/vscripts/sh_flowstate_ui.gnut`

<a id="_Flowstate_UiHandlePayload"></a>
### _Flowstate_UiHandlePayload

```
void _Flowstate_UiHandlePayload( array<string> lines )
```
- kind script; VM CLIENT; family Flowstate; source `scripts/vscripts/sh_flowstate_ui.gnut`

<a id="_Flowstate_UiHandlePoll"></a>
### _Flowstate_UiHandlePoll

```
void _Flowstate_UiHandlePoll( table msg )
```
- kind script; VM CLIENT; family Flowstate; source `scripts/vscripts/sh_flowstate_ui.gnut`

<a id="_Flowstate_UiIdOk"></a>
### _Flowstate_UiIdOk

```
bool _Flowstate_UiIdOk( string id )
```
- kind script; VM SERVER, CLIENT, UI; family Flowstate; source `scripts/vscripts/sh_flowstate_ui.gnut`

<a id="_Flowstate_UiKeyKnown"></a>
### _Flowstate_UiKeyKnown

```
bool _Flowstate_UiKeyKnown( string kind, string key )
```
- kind script; VM CLIENT; family Flowstate; source `scripts/vscripts/sh_flowstate_ui.gnut`

<a id="_Flowstate_UiKindKnown"></a>
### _Flowstate_UiKindKnown

```
bool _Flowstate_UiKindKnown( string kind )
```
- kind script; VM CLIENT; family Flowstate; source `scripts/vscripts/sh_flowstate_ui.gnut`

<a id="_Flowstate_UiLayout"></a>
### _Flowstate_UiLayout

```
void _Flowstate_UiLayout(  )
```
- kind script; VM CLIENT; family Flowstate; source `scripts/vscripts/sh_flowstate_ui.gnut`

<a id="_Flowstate_UiLogOnce"></a>
### _Flowstate_UiLogOnce

```
void _Flowstate_UiLogOnce( string key, string text )
```
- kind script; VM CLIENT; family Flowstate; source `scripts/vscripts/sh_flowstate_ui.gnut`

<a id="_Flowstate_UiNextPollId"></a>
### _Flowstate_UiNextPollId

```
int _Flowstate_UiNextPollId(  )
```
- kind native; VM SERVER; family Flowstate; source `src/vscript/mod_script_natives.cpp`

<a id="_Flowstate_UiNumOk"></a>
### _Flowstate_UiNumOk

```
bool _Flowstate_UiNumOk( var value )
```
- kind script; VM CLIENT; family Flowstate; source `scripts/vscripts/sh_flowstate_ui.gnut`

<a id="_Flowstate_UiOnPollKey1"></a>
### _Flowstate_UiOnPollKey1

```
void _Flowstate_UiOnPollKey1( var button )
```
- kind script; VM CLIENT; family Flowstate; source `scripts/vscripts/sh_flowstate_ui.gnut`

<a id="_Flowstate_UiOnPollKey2"></a>
### _Flowstate_UiOnPollKey2

```
void _Flowstate_UiOnPollKey2( var button )
```
- kind script; VM CLIENT; family Flowstate; source `scripts/vscripts/sh_flowstate_ui.gnut`

<a id="_Flowstate_UiOnPollKey3"></a>
### _Flowstate_UiOnPollKey3

```
void _Flowstate_UiOnPollKey3( var button )
```
- kind script; VM CLIENT; family Flowstate; source `scripts/vscripts/sh_flowstate_ui.gnut`

<a id="_Flowstate_UiOnPollKey4"></a>
### _Flowstate_UiOnPollKey4

```
void _Flowstate_UiOnPollKey4( var button )
```
- kind script; VM CLIENT; family Flowstate; source `scripts/vscripts/sh_flowstate_ui.gnut`

<a id="_Flowstate_UiOnPollKey5"></a>
### _Flowstate_UiOnPollKey5

```
void _Flowstate_UiOnPollKey5( var button )
```
- kind script; VM CLIENT; family Flowstate; source `scripts/vscripts/sh_flowstate_ui.gnut`

<a id="_Flowstate_UiOnPollKey6"></a>
### _Flowstate_UiOnPollKey6

```
void _Flowstate_UiOnPollKey6( var button )
```
- kind script; VM CLIENT; family Flowstate; source `scripts/vscripts/sh_flowstate_ui.gnut`

<a id="_Flowstate_UiOnSpectateChanged"></a>
### _Flowstate_UiOnSpectateChanged

```
void _Flowstate_UiOnSpectateChanged( entity spectatingPlayer, entity spectatorTarget )
```
- kind script; VM CLIENT; family Flowstate; source `scripts/vscripts/sh_flowstate_ui.gnut`
- The server never resends an unchanged status, so the items stay and only the RUIs are rebuilt.

<a id="_Flowstate_UiOnSpectatorTargetChanged"></a>
### _Flowstate_UiOnSpectatorTargetChanged

```
void _Flowstate_UiOnSpectatorTargetChanged( entity spectatingPlayer, entity prevSpectatorTarget, entity newSpectatorTarget )
```
- kind script; VM CLIENT; family Flowstate; source `scripts/vscripts/sh_flowstate_ui.gnut`

<a id="_Flowstate_UiPlayerOk"></a>
### _Flowstate_UiPlayerOk

```
bool _Flowstate_UiPlayerOk( entity player )
```
- kind native; VM SERVER; family Flowstate; source `src/vscript/mod_script_natives.cpp`

<a id="_Flowstate_UiRateTake"></a>
### _Flowstate_UiRateTake

```
bool _Flowstate_UiRateTake( entity player )
```
- kind native; VM SERVER; family Flowstate; source `src/vscript/mod_script_natives.cpp`

<a id="_Flowstate_UiReadColor"></a>
### _Flowstate_UiReadColor

```
vector ornull _Flowstate_UiReadColor( table msg )
```
- kind script; VM CLIENT; family Flowstate; source `scripts/vscripts/sh_flowstate_ui.gnut`

<a id="_Flowstate_UiRegisterPollKeys"></a>
### _Flowstate_UiRegisterPollKeys

```
void _Flowstate_UiRegisterPollKeys(  )
```
- kind script; VM CLIENT; family Flowstate; source `scripts/vscripts/sh_flowstate_ui.gnut`

<a id="_Flowstate_UiRemoveItemAt"></a>
### _Flowstate_UiRemoveItemAt

```
void _Flowstate_UiRemoveItemAt( int idx )
```
- kind script; VM CLIENT; family Flowstate; source `scripts/vscripts/sh_flowstate_ui.gnut`

<a id="_Flowstate_UiRemoveKind"></a>
### _Flowstate_UiRemoveKind

```
void _Flowstate_UiRemoveKind( string kind )
```
- kind script; VM CLIENT; family Flowstate; source `scripts/vscripts/sh_flowstate_ui.gnut`

<a id="_Flowstate_UiSendPayload"></a>
### _Flowstate_UiSendPayload

```
bool _Flowstate_UiSendPayload( entity player, table payload )
```
- kind script; VM SERVER; family Flowstate; source `scripts/vscripts/sh_flowstate_ui.gnut`

<a id="_Flowstate_UiSendPollAnswer"></a>
### _Flowstate_UiSendPollAnswer

```
void _Flowstate_UiSendPollAnswer( int n )
```
- kind script; VM CLIENT; family Flowstate; source `scripts/vscripts/sh_flowstate_ui.gnut`

<a id="_Flowstate_UiSendPollCancel"></a>
### _Flowstate_UiSendPollCancel

```
void _Flowstate_UiSendPollCancel( entity player, int pollId )
```
- kind script; VM SERVER; family Flowstate; source `scripts/vscripts/sh_flowstate_ui.gnut`

<a id="_Flowstate_UiStatusInit"></a>
### _Flowstate_UiStatusInit

```
void _Flowstate_UiStatusInit( entity player )
```
- kind script; VM SERVER; family Flowstate; source `scripts/vscripts/sh_flowstate_ui.gnut`

<a id="_Flowstate_UiThread"></a>
### _Flowstate_UiThread

```
void _Flowstate_UiThread(  )
```
- kind script; VM CLIENT; family Flowstate; source `scripts/vscripts/sh_flowstate_ui.gnut`

<a id="_Flowstate_UiToFloat"></a>
### _Flowstate_UiToFloat

```
float _Flowstate_UiToFloat( var value )
```
- kind script; VM CLIENT; family Flowstate; source `scripts/vscripts/sh_flowstate_ui.gnut`
- The client raises on float( x ) when x already holds a float.

<a id="_Flowstate_UiUnregisterPollKeys"></a>
### _Flowstate_UiUnregisterPollKeys

```
void _Flowstate_UiUnregisterPollKeys(  )
```
- kind script; VM CLIENT; family Flowstate; source `scripts/vscripts/sh_flowstate_ui.gnut`

<a id="_Flowstate_UiVoteCommand"></a>
### _Flowstate_UiVoteCommand

```
void _Flowstate_UiVoteCommand( array<string> args )
```
- kind script; VM CLIENT; family Flowstate; source `scripts/vscripts/sh_flowstate_ui.gnut`

<a id="_Flowstate_UserInfoBool"></a>
### _Flowstate_UserInfoBool

```
bool _Flowstate_UserInfoBool( entity player, string key, bool defaultValue )
```
- kind native; VM SERVER; family Flowstate; source `src/vscript/mod_script_natives.cpp`

<a id="_Flowstate_UserInfoFloat"></a>
### _Flowstate_UserInfoFloat

```
float _Flowstate_UserInfoFloat( entity player, string key, float defaultValue )
```
- kind native; VM SERVER; family Flowstate; source `src/vscript/mod_script_natives.cpp`

<a id="_Flowstate_UserInfoInt"></a>
### _Flowstate_UserInfoInt

```
int _Flowstate_UserInfoInt( entity player, string key, int defaultValue )
```
- kind native; VM SERVER; family Flowstate; source `src/vscript/mod_script_natives.cpp`

<a id="_Flowstate_UserInfoString"></a>
### _Flowstate_UserInfoString

```
string _Flowstate_UserInfoString( entity player, string key, string defaultValue )
```
- kind native; VM SERVER; family Flowstate; source `src/vscript/mod_script_natives.cpp`

<a id="AIMTL_C_FLOWSTATE"></a>
### AIMTL_C_FLOWSTATE

```
const vector AIMTL_C_FLOWSTATE = < 0.9569, 0.9686, 0.9804 >
```
- kind script; VM CLIENT, UI; family Flowstate; const; source `scripts/vscripts/gamemodes/fs_aimtrainer/aimt/sh_aimt_layout.gnut`

<a id="ClientCallback_Flowstate_PollAnswer"></a>
### ClientCallback_Flowstate_PollAnswer

```
void ClientCallback_Flowstate_PollAnswer( entity player, int pollId, int option )
```
- kind script; VM SERVER; family Flowstate; source `scripts/vscripts/sh_flowstate_ui.gnut`

<a id="CodeCallback_Flowstate_ConCommand"></a>
### CodeCallback_Flowstate_ConCommand

```
void CodeCallback_Flowstate_ConCommand( string name )
```
- kind script; VM SERVER, CLIENT, UI; family Flowstate; source `scripts/vscripts/sh_flowstate_api.gnut`

<a id="CodeCallback_Flowstate_OnChatCommand"></a>
### CodeCallback_Flowstate_OnChatCommand

```
void CodeCallback_Flowstate_OnChatCommand( entity player, string name )
```
- kind script; VM SERVER; family Flowstate; source `scripts/vscripts/sh_flowstate_chat.gnut`

<a id="CodeCallback_Flowstate_OnChatMessage"></a>
### CodeCallback_Flowstate_OnChatMessage

```
void CodeCallback_Flowstate_OnChatMessage( entity player, string text, bool isTeam )
```
- kind script; VM SERVER; family Flowstate; source `scripts/vscripts/sh_flowstate_chat.gnut`

<a id="CodeCallback_Flowstate_OnChatMessageReceived"></a>
### CodeCallback_Flowstate_OnChatMessageReceived

```
void CodeCallback_Flowstate_OnChatMessageReceived( int senderSlot, string senderName, string text, bool isTeam, bool isServer, bool isAdmin )
```
- kind script; VM CLIENT; family Flowstate; source `scripts/vscripts/sh_flowstate_chat.gnut`

<a id="DEV_SpawnFlowstateDummyAtCrosshair"></a>
### DEV_SpawnFlowstateDummyAtCrosshair

```
entity DEV_SpawnFlowstateDummyAtCrosshair( entity player, int shieldLevel = -1 )
```
- kind script; VM SERVER; family Flowstate; source `scripts/vscripts/ai/_ai_utility.gnut`
- Purpose: Spawn a Flowstate-style strafing training dummy at crosshair. Recreates StartStraferDummyChallenge spawn+strafe setup as a one-shot crosshair spawn (same pattern as other DEV_Spawn*AtCrosshair helpers).

<a id="DEV_SpawnFlowstateHardDummyAtCrosshair"></a>
### DEV_SpawnFlowstateHardDummyAtCrosshair

```
entity DEV_SpawnFlowstateHardDummyAtCrosshair( entity player, int shieldLevel = -1 )
```
- kind script; VM SERVER; family Flowstate; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="Flowstate_AddCallback_OnChatMessage"></a>
### Flowstate_AddCallback_OnChatMessage

```
void Flowstate_AddCallback_OnChatMessage( void functionref( FlowstateChatMessage msg ) callback )
```
- kind script; VM SERVER; family Flowstate; since s30.1; source `scripts/vscripts/sh_flowstate_chat.gnut`

Adds a server chat filter callback. Callbacks run in registration order and see earlier edits; set msg.blocked to stop delivery and msg.text to edit. Text is rechecked after the chain.

```squirrel
void function Filter( FlowstateChatMessage msg )
{
	if ( msg.text == "badword" )
		msg.blocked = true
}

Flowstate_AddCallback_OnChatMessage( Filter )
```

<a id="Flowstate_AddCallback_OnChatMessageReceived"></a>
### Flowstate_AddCallback_OnChatMessageReceived

```
void Flowstate_AddCallback_OnChatMessageReceived( void functionref( FlowstateClientChatMessage msg ) callback )
```
- kind script; VM CLIENT; family Flowstate; since s30.1; source `scripts/vscripts/sh_flowstate_chat.gnut`

Adds a CLIENT chat receive callback for SayText, ChatBuilder and Hud chat lines. Edit msg.text or set msg.blocked; admin messages are readable but their text and block flag are discarded. Callbacks run on the main thread.

```squirrel
void function OnChat( FlowstateClientChatMessage msg )
{
	if ( msg.text == "spam" )
		msg.blocked = true
}

Flowstate_AddCallback_OnChatMessageReceived( OnChat )
```

<a id="Flowstate_AddCallback_OnClientCommand"></a>
### Flowstate_AddCallback_OnClientCommand

```
void Flowstate_AddCallback_OnClientCommand( void functionref( entity player, array<string> args ) callback )
```
- kind script; VM SERVER; family Flowstate; since s30.1; source `scripts/vscripts/sh_flowstate_api.gnut`

Adds a server observer for client console commands. It runs before the stock handler, gets a fresh copy of the arguments with the command name first, skips bridge-internal commands, and does not consume the command.

```squirrel
void function OnCmd( entity player, array<string> args )
{
	if ( args.len() > 0 && args[0] == "noclip" )
		printt( "noclip from " + string( player ) )
}

Flowstate_AddCallback_OnClientCommand( OnCmd )
```

<a id="Flowstate_AddCallback_OnModSettingChanged"></a>
### Flowstate_AddCallback_OnModSettingChanged

```
void Flowstate_AddCallback_OnModSettingChanged( string conVar, void functionref( string value ) callback )
```
- kind script; VM CLIENT, UI; family Flowstate; since s30.1; source `scripts/vscripts/sh_flowstate_api.gnut`

Watches one mod-owned ConVar on the CLIENT or UI and calls the callback with its new string value when it changes, including from the console. Implementation polls watched names every 0.5 s.

```squirrel
void function OnChanged( string value )
{
	printt( "setting is now " + value )
}

Flowstate_AddCallback_OnModSettingChanged( "mymod_enabled", OnChanged )
```

<a id="Flowstate_AddChatCommand"></a>
### Flowstate_AddChatCommand

```
void Flowstate_AddChatCommand( string name, void functionref( entity player, array<string> args ) callback, string help = "" )
```
- kind script; VM SERVER; family Flowstate; since s30.1; source `scripts/vscripts/sh_flowstate_chat.gnut`

Registers a !name chat command on the server. The name is lowercase [a-z][a-z0-9_]{2,31}; !help is built in when commands exist. The callback gets the sender and the arguments after the command name.

```squirrel
void function OnStats( entity player, array<string> args )
{
	Flowstate_ChatPrint( player, "Stats: 0 deaths" )
}

Flowstate_AddChatCommand( "stats", OnStats, "Show your stats" )
```

<a id="Flowstate_AddConCommand"></a>
### Flowstate_AddConCommand

```
void Flowstate_AddConCommand( string name, void functionref( array<string> args ) callback, string help = "" )
```
- kind script; VM SERVER, CLIENT, UI; family Flowstate; since s30.1; source `scripts/vscripts/sh_flowstate_api.gnut`
- Console commands

Registers a real console command in the current VM. The name is [a-z][a-z0-9_]{2,63}; protected, engine and duplicate names are refused. The callback receives the arguments after the command name and runs on the main thread.

```squirrel
void function OnPing( array<string> args )
{
	printt( "pong " + string( args.len() ) )
}

Flowstate_AddConCommand( "mymod_ping", OnPing, "Print pong" )
```

<a id="Flowstate_AddCustomScoreEventMessage"></a>
### Flowstate_AddCustomScoreEventMessage

```
void Flowstate_AddCustomScoreEventMessage( string eventText, float duration )
```
- kind script; VM CLIENT; family Flowstate; since s30.1; source `scripts/vscripts/sh_fs_local_msg.gnut`
- Score splash (Lockdown look). Queues; multiple messages stack.

CLIENT: queues a Lockdown-style score splash message for eventText. Multiple messages stack.

```squirrel
Flowstate_AddCustomScoreEventMessage( "ROUND WON", 3.0 )
```

<a id="FlowState_AdminTgive"></a>
### FlowState_AdminTgive

```
bool FlowState_AdminTgive(  )
```
- kind script; VM SERVER, CLIENT, UI; family Flowstate; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_helpers.gnut`

<a id="Flowstate_Afk_Init"></a>
### Flowstate_Afk_Init

```
void Flowstate_Afk_Init(  )
```
- kind script; VM SERVER; family Flowstate; since s30.1; source `scripts/vscripts/gamemodes/fs_1v1/_antiafk.nut`

SERVER: reads the anti-AFK playlist vars (warn, grace, interval, kick enable, thread enable) into file state and logs once.

```squirrel
Flowstate_Afk_Init()
```

<a id="Flowstate_AutoChangeLevelRounds"></a>
### Flowstate_AutoChangeLevelRounds

```
int Flowstate_AutoChangeLevelRounds(  )
```
- kind script; VM SERVER, CLIENT, UI; family Flowstate; since s30.1; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_helpers.gnut`

Returns the flowstateRoundsBeforeChangeLevel playlist value, default 2.

```squirrel
int rounds = Flowstate_AutoChangeLevelRounds()
```

<a id="Flowstate_CancelPoll"></a>
### Flowstate_CancelPoll

```
void Flowstate_CancelPoll( entity player, int pollId )
```
- kind script; VM SERVER; family Flowstate; since s30.1; source `scripts/vscripts/sh_flowstate_ui.gnut`

Cancels the player's live poll when pollId matches it. The player's callback is not called.

```squirrel
Flowstate_CancelPoll( player, pollId )
```

<a id="Flowstate_ChatBroadcast"></a>
### Flowstate_ChatBroadcast

```
void Flowstate_ChatBroadcast( string text, vector color = <255, 255, 255> )
```
- kind script; VM SERVER; family Flowstate; since s30.1; source `scripts/vscripts/sh_flowstate_chat.gnut`

Sends one message to every connected player's chat. Text splits over 64-byte segments on character boundaries; S30 chat renders plain text.

```squirrel
Flowstate_ChatBroadcast( "Round starting in 10 seconds." )
```

<a id="Flowstate_ChatPrint"></a>
### Flowstate_ChatPrint

```
bool Flowstate_ChatPrint( entity player, string text, vector color = <255, 255, 255> )
```
- kind script; VM SERVER; family Flowstate; since s30.1; source `scripts/vscripts/sh_flowstate_chat.gnut`

Sends one message to a player's chat. Text splits over 64-byte segments on character boundaries; colour is accepted but S30 chat renders plain text. Returns false for a bad player or text.

```squirrel
Flowstate_ChatPrint( player, "Welcome to the server." )
```

<a id="Flowstate_ChatSendAs"></a>
### Flowstate_ChatSendAs

```
void Flowstate_ChatSendAs( entity sender, string text, bool isTeam = false )
```
- kind script; VM SERVER; family Flowstate; since s30.1; source `scripts/vscripts/sh_flowstate_chat.gnut`

Sends a chat line as if another entity said it, through the normal recipient rules (team, dead, comms bans). Hooks do not run again. Bots may be the sender. Returns false on bad input.

```squirrel
Flowstate_ChatSendAs( sender, "Supply drop incoming!", true )
```

<a id="Flowstate_ChatWrite"></a>
### Flowstate_ChatWrite

```
void Flowstate_ChatWrite( string text, vector color = <255, 255, 255> )
```
- kind script; VM CLIENT; family Flowstate; since s30.1; source `scripts/vscripts/sh_flowstate_chat.gnut`

Writes a local chat line on the CLIENT. S30 renders chat as plain text, so colour is not drawn; the function still accepts it.

```squirrel
Flowstate_ChatWrite( "Local notice" )
```

<a id="Flowstate_CheckForLv4MagazinesAndRefillAmmo"></a>
### Flowstate_CheckForLv4MagazinesAndRefillAmmo

```
void Flowstate_CheckForLv4MagazinesAndRefillAmmo( entity player )
```
- kind script; VM SERVER; family Flowstate; since s30.1; source `scripts/vscripts/workarounds.gnut`

Stub in workarounds.gnut on S30: logs a warning and does nothing.

```squirrel
Flowstate_CheckForLv4MagazinesAndRefillAmmo( player )
```

<a id="Flowstate_CheckForMapTriggersRemoval"></a>
### Flowstate_CheckForMapTriggersRemoval

```
void Flowstate_CheckForMapTriggersRemoval( bool removeAll )
```
- kind script; VM SERVER; family Flowstate; since s30.1; source `scripts/vscripts/custom_maps/_fs_movement_maps.gnut`
- Runs once at load: maps built outside the playable space would otherwise kill or bounce players.

SERVER once at load: removes trigger_hurt and trigger_out_of_bounds entities from custom maps (or all matching triggers when removeAll is true).

```squirrel
Flowstate_CheckForMapTriggersRemoval( false )
```

<a id="FlowState_ChosenAdminCharacter"></a>
### FlowState_ChosenAdminCharacter

```
int FlowState_ChosenAdminCharacter(  )
```
- kind script; VM SERVER, CLIENT, UI; family Flowstate; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_helpers.gnut`

<a id="FlowState_ChosenCharacter"></a>
### FlowState_ChosenCharacter

```
int FlowState_ChosenCharacter(  )
```
- kind script; VM SERVER, CLIENT, UI; family Flowstate; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_helpers.gnut`

<a id="Flowstate_ClearStatusMessage"></a>
### Flowstate_ClearStatusMessage

```
void Flowstate_ClearStatusMessage( entity player, string id )
```
- kind script; VM SERVER; family Flowstate; since s30.1; source `scripts/vscripts/sh_flowstate_ui.gnut`

Removes one named status item from a player's HUD, or all of them when id is empty.

```squirrel
Flowstate_ClearStatusMessage( player, "kills" )
```

<a id="Flowstate_ClientPrint"></a>
### Flowstate_ClientPrint

```
void Flowstate_ClientPrint( entity player, string text )
```
- kind script; VM SERVER; family Flowstate; since s30.1; source `scripts/vscripts/sh_flowstate_ui.gnut`

Prints one line to a player's client console. Text 512 bytes; rate limited per player.

```squirrel
Flowstate_ClientPrint( player, "Loaded FlowstateSample" )
```

<a id="Flowstate_CreatePoll"></a>
### Flowstate_CreatePoll

```
int Flowstate_CreatePoll( entity player, string question, array<string> options, float duration, void functionref( entity player, int option ) callback )
```
- kind script; VM SERVER; family Flowstate; since s30.1; source `scripts/vscripts/sh_flowstate_ui.gnut`

Starts a one-at-a-time poll on a player's HUD with 2 to 6 options (64 bytes each), question 128 and duration 0.5 to 60. Returns the poll id. The callback receives the 0-based option index, or -1 on timeout; a new poll or cancel replaces the old one.

```squirrel
void function OnVote( entity player, int option )
{
	Flowstate_ChatPrint( player, "Vote: " + string( option ) )
}

int pollId = Flowstate_CreatePoll( player, "Next map?", [ "Arena", "Range" ], 15.0, OnVote )
```

<a id="Flowstate_DecodeJSON"></a>
### Flowstate_DecodeJSON

```
table Flowstate_DecodeJSON( string text )
```
- kind script; VM SERVER, CLIENT, UI; family Flowstate; since s30.1; source `scripts/vscripts/sh_flowstate_api.gnut`

Parses JSON text into a table. Returns an empty table when the text is invalid or the root is not an object; integers outside int32 become floats and the last duplicate key wins.

```squirrel
table t = Flowstate_DecodeJSON( "{\"score\":7,\"name\":\"ace\"}" )
printt( string( t["score"] ) )
```

<a id="Flowstate_DecodeJSONValue"></a>
### Flowstate_DecodeJSONValue

```
var Flowstate_DecodeJSONValue( string text )
```
- kind script; VM SERVER, CLIENT, UI; family Flowstate; since s30.1; source `scripts/vscripts/sh_flowstate_api.gnut`
- JSON

Parses any JSON value into a script value, or null on bad text. Integers outside int32 become floats.

```squirrel
var v = Flowstate_DecodeJSONValue( "[1,2,3]" )
if ( typeof( v ) == "array" )
	printt( "items=" + string( expect array( v ).len() ) )
```

<a id="Flowstate_DoorsEnabled"></a>
### Flowstate_DoorsEnabled

```
bool Flowstate_DoorsEnabled(  )
```
- kind script; VM SERVER, CLIENT, UI; family Flowstate; since s30.1; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_helpers.gnut`

Returns the flowstateDoorsEnabled playlist bool, default false.

```squirrel
if ( Flowstate_DoorsEnabled() )
	printt( "doors on" )
```

<a id="Flowstate_EnableAutoChangeLevel"></a>
### Flowstate_EnableAutoChangeLevel

```
bool Flowstate_EnableAutoChangeLevel(  )
```
- kind script; VM SERVER, CLIENT, UI; family Flowstate; since s30.1; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_helpers.gnut`

Returns the flowstateAutoChangeLevelEnable playlist bool, default false.

```squirrel
if ( Flowstate_EnableAutoChangeLevel() )
	printt( "auto map change on" )
```

<a id="FlowState_EnableMovementGym"></a>
### FlowState_EnableMovementGym

```
bool FlowState_EnableMovementGym(  )
```
- kind script; VM SERVER, CLIENT; family Flowstate; source `scripts/vscripts/gamemodes/fs_movementgym/sh_movement_gym.gnut`

<a id="FlowState_EnableMovementGymLogs"></a>
### FlowState_EnableMovementGymLogs

```
bool FlowState_EnableMovementGymLogs(  )
```
- kind script; VM SERVER, CLIENT; family Flowstate; source `scripts/vscripts/gamemodes/fs_movementgym/sh_movement_gym.gnut`

<a id="Flowstate_EncodeJSON"></a>
### Flowstate_EncodeJSON

```
string Flowstate_EncodeJSON( var value )
```
- kind script; VM SERVER, CLIENT, UI; family Flowstate; since s30.1; source `scripts/vscripts/sh_flowstate_api.gnut`

Encodes null, bool, int, float, string, array, table and vector as JSON text. Keys are sorted, 1.0 stays a float, non-finite floats become null, and any other type or depth over 32 returns an empty string.

```squirrel
table doc = { name = "ace", score = 7 }
string text = Flowstate_EncodeJSON( doc )
if ( text != "" )
	printt( text )
```

<a id="Flowstate_FetchToken"></a>
### Flowstate_FetchToken

```
string Flowstate_FetchToken( int tokenID )
```
- kind script; VM SERVER, CLIENT; family Flowstate; since s30.1; source `scripts/vscripts/sh_fs_local_msg.gnut`

Looks up a registered localization ref by token id and returns it, or empty for id 0 or an unknown id.

```squirrel
string ref = Flowstate_FetchToken( 4 )
```

<a id="Flowstate_FetchTokenID"></a>
### Flowstate_FetchTokenID

```
int Flowstate_FetchTokenID( string ref )
```
- kind script; VM SERVER; family Flowstate; since s30.1; source `scripts/vscripts/sh_fs_local_msg.gnut`

SERVER: returns the token id for a registered ref; 0 for an empty or unknown ref (unknown logs once).

```squirrel
int token = Flowstate_FetchTokenID( "#FS_ROUND_START" )
```

<a id="Flowstate_FileIsFolder"></a>
### Flowstate_FileIsFolder

```
bool Flowstate_FileIsFolder( string modId, string path )
```
- kind script; VM SERVER, CLIENT, UI; family Flowstate; since s30.1; source `scripts/vscripts/sh_flowstate_api.gnut`

True when the path in the mod file area is an existing folder.

```squirrel
if ( Flowstate_FileIsFolder( FLOWSTATE_MOD_ID, "saves" ) )
	printt( "folder present" )
```

<a id="Flowstate_FileSize"></a>
### Flowstate_FileSize

```
int Flowstate_FileSize( string modId, string path )
```
- kind script; VM SERVER, CLIENT, UI; family Flowstate; since s30.1; source `scripts/vscripts/sh_flowstate_api.gnut`
- Files

Size in bytes of a file in the mod file area, or -1 when missing or invalid.

```squirrel
int size = Flowstate_FileSize( FLOWSTATE_MOD_ID, "state.json" )
if ( size >= 0 )
	printt( "bytes=" + string( size ) )
```

<a id="Flowstate_FileSpaceRemaining"></a>
### Flowstate_FileSpaceRemaining

```
int Flowstate_FileSpaceRemaining( string modId )
```
- kind script; VM SERVER, CLIENT, UI; family Flowstate; since s30.1; source `scripts/vscripts/sh_flowstate_api.gnut`

Bytes left of this mod's file quota, or -1 when the mod id is invalid.

```squirrel
printt( "free=" + string( Flowstate_FileSpaceRemaining( FLOWSTATE_MOD_ID ) ) )
```

<a id="FlowState_ForceAdminCharacter"></a>
### FlowState_ForceAdminCharacter

```
bool FlowState_ForceAdminCharacter(  )
```
- kind script; VM SERVER, CLIENT, UI; family Flowstate; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_helpers.gnut`

<a id="Flowstate_GetDissolveTime"></a>
### Flowstate_GetDissolveTime

```
float Flowstate_GetDissolveTime(  )
```
- kind script; VM SERVER, CLIENT, UI; family Flowstate; since s30.1; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_helpers.gnut`

Returns the dissolve_drops_time playlist float, default 7.

```squirrel
float t = Flowstate_GetDissolveTime()
```

<a id="Flowstate_GetMod"></a>
### Flowstate_GetMod

```
FlowstateModInfo ornull Flowstate_GetMod( string id )
```
- kind script; VM SERVER, CLIENT, UI; family Flowstate; since s30.1; source `scripts/vscripts/sh_flowstate_api.gnut`

Finds one installed mod by id, case-insensitive, or returns null when it is not installed.

```squirrel
FlowstateModInfo ornull m = Flowstate_GetMod( "R5Flowstate.FlowstateSample" )
if ( m != null )
	printt( expect FlowstateModInfo( m ).version )
```

<a id="Flowstate_GetMods"></a>
### Flowstate_GetMods

```
array<FlowstateModInfo> Flowstate_GetMods(  )
```
- kind script; VM SERVER, CLIENT, UI; family Flowstate; since s30.1; source `scripts/vscripts/sh_flowstate_api.gnut`

Returns every installed mod as FlowstateModInfo records, cached per VM until the installed-mod epoch changes.

```squirrel
foreach ( FlowstateModInfo m in Flowstate_GetMods() )
{
	printt( m.id + " enabled=" + string( m.enabled ) )
}
```

<a id="Flowstate_GetUserInfo"></a>
### Flowstate_GetUserInfo

```
string Flowstate_GetUserInfo( entity player, string key, string defaultValue )
```
- kind script; VM SERVER; family Flowstate; since s30.1; source `scripts/vscripts/sh_flowstate_api.gnut`
- The value is text the player chose in their own client settings (up to 256 bytes); treat it as untrusted input and never as a secret. Secret keys, bots and missing keys give defaultValue.

Reads a replicated client ConVar value as text for a player. Secret keys (password, token, auth, key, secret and the convar guard list), bots and missing keys give defaultValue. The value is player-chosen text up to 256 bytes: treat it as untrusted.

```squirrel
string name = Flowstate_GetUserInfo( player, "name", "player" )
Flowstate_ChatPrint( player, "Hello " + name )
```

<a id="Flowstate_GetUserInfoBool"></a>
### Flowstate_GetUserInfoBool

```
bool Flowstate_GetUserInfoBool( entity player, string key, bool defaultValue )
```
- kind script; VM SERVER; family Flowstate; since s30.1; source `scripts/vscripts/sh_flowstate_api.gnut`

Reads a client ConVar as a bool (0/1/true/false); anything else gives defaultValue. Secret keys, bots and missing keys give defaultValue.

```squirrel
bool muted = Flowstate_GetUserInfoBool( player, "cl_mute_all", false )
```

<a id="Flowstate_GetUserInfoFloat"></a>
### Flowstate_GetUserInfoFloat

```
float Flowstate_GetUserInfoFloat( entity player, string key, float defaultValue )
```
- kind script; VM SERVER; family Flowstate; since s30.1; source `scripts/vscripts/sh_flowstate_api.gnut`

Reads a client ConVar as a finite float; non-finite or unparseable text gives defaultValue. Secret keys, bots and missing keys give defaultValue.

```squirrel
float fov = Flowstate_GetUserInfoFloat( player, "fov", 90.0 )
```

<a id="Flowstate_GetUserInfoInt"></a>
### Flowstate_GetUserInfoInt

```
int Flowstate_GetUserInfoInt( entity player, string key, int defaultValue )
```
- kind script; VM SERVER; family Flowstate; since s30.1; source `scripts/vscripts/sh_flowstate_api.gnut`

Reads a client ConVar as an int; the full string must parse or defaultValue is returned. Secret keys, bots and missing keys give defaultValue.

```squirrel
int sens = Flowstate_GetUserInfoInt( player, "mouse_sensitivity", 5 )
```

<a id="Flowstate_InitAFKThreadForPlayer"></a>
### Flowstate_InitAFKThreadForPlayer

```
void Flowstate_InitAFKThreadForPlayer( entity player )
```
- kind script; VM SERVER; family Flowstate; since s30.1; source `scripts/vscripts/gamemodes/fs_1v1/_antiafk.nut`

SERVER: attaches the anti-AFK callbacks and movement baseline for a valid non-admin player when AFK kick and the AFK thread are enabled.

```squirrel
Flowstate_InitAFKThreadForPlayer( player )
```

<a id="Flowstate_IsDedicated"></a>
### Flowstate_IsDedicated

```
bool Flowstate_IsDedicated(  )
```
- kind script; VM SERVER; family Flowstate; since s30.1; source `scripts/vscripts/sh_flowstate_api.gnut`

True when the SERVER VM is running in the dedicated server rather than a listen host.

```squirrel
if ( Flowstate_IsDedicated() )
	printt( "dedicated server" )
```

<a id="Flowstate_IsGame1v1Type"></a>
### Flowstate_IsGame1v1Type

```
bool Flowstate_IsGame1v1Type(  )
```
- kind script; VM SERVER, CLIENT, UI; family Flowstate; since s30.1; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_helpers.gnut`

True when the current playlist or active game mode is fs_1v1.

```squirrel
if ( Flowstate_IsGame1v1Type() )
	printt( "1v1 rules" )
```

<a id="Flowstate_IsLGDuels"></a>
### Flowstate_IsLGDuels

```
bool Flowstate_IsLGDuels(  )
```
- kind script; VM SERVER, CLIENT, UI; family Flowstate; since s30.1; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_helpers.gnut`

True when the current playlist name is fs_lgduels_1v1.

```squirrel
if ( Flowstate_IsLGDuels() )
	printt( "LG duels" )
```

<a id="Flowstate_IsModEnabled"></a>
### Flowstate_IsModEnabled

```
bool Flowstate_IsModEnabled( string id )
```
- kind script; VM SERVER, CLIENT, UI; family Flowstate; since s30.1; source `scripts/vscripts/sh_flowstate_api.gnut`

True when the named mod is installed and enabled in this product's current session mask.

```squirrel
if ( Flowstate_IsModEnabled( "R5Flowstate.FlowstateSample" ) )
	printt( "sample is on" )
```

<a id="Flowstate_IsMovementGym"></a>
### Flowstate_IsMovementGym

```
bool Flowstate_IsMovementGym(  )
```
- kind script; VM SERVER, CLIENT; family Flowstate; since s30.1; source `scripts/vscripts/gamemodes/fs_movementgym/sh_movement_gym.gnut`

True when the current playlist name is fs_movementgym.

```squirrel
if ( Flowstate_IsMovementGym() )
	printt( "movement gym" )
```

<a id="FlowState_KickHighPingPlayer"></a>
### FlowState_KickHighPingPlayer

```
bool FlowState_KickHighPingPlayer(  )
```
- kind script; VM SERVER, CLIENT, UI; family Flowstate; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_helpers.gnut`

<a id="Flowstate_LgDuels1v1_Init"></a>
### Flowstate_LgDuels1v1_Init

```
void Flowstate_LgDuels1v1_Init(  )
```
- kind script; VM SERVER; family Flowstate; since s30.1; source `scripts/vscripts/gamemodes/fs_lgduels_1v1/_fs_lgduels_1v1.nut`

SERVER init for the fs_lgduels_1v1 playlist: sets the spawn playlist and weapon settings.

```squirrel
Flowstate_LgDuels1v1_Init()
```

<a id="Flowstate_LoadJSONFile"></a>
### Flowstate_LoadJSONFile

```
table Flowstate_LoadJSONFile( string modId, string path )
```
- kind script; VM SERVER, CLIENT, UI; family Flowstate; since s30.1; source `scripts/vscripts/sh_flowstate_api.gnut`

Reads a JSON file from the mod file area and decodes it as a table. Returns an empty table when the file is missing or its root is not an object.

```squirrel
table state = Flowstate_LoadJSONFile( FLOWSTATE_MOD_ID, "state.json" )
if ( "visits" in state )
	if ( "visits" in state )
	printt( "visits=" + string( state["visits"] ) )
```

<a id="FlowState_MaxPingAllowed"></a>
### FlowState_MaxPingAllowed

```
int FlowState_MaxPingAllowed(  )
```
- kind script; VM SERVER, CLIENT, UI; family Flowstate; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_helpers.gnut`

<a id="Flowstate_ModSettings_AddButton"></a>
### Flowstate_ModSettings_AddButton

```
void Flowstate_ModSettings_AddButton( string modId, string label, void functionref() callback )
```
- kind script; VM UI; family Flowstate; since s30.1; source `scripts/vscripts/sh_flowstate_api.gnut`

UI ModInit: adds a button row with a callback. Buttons never run on their own; the callback runs in try/catch only when the user presses the row.

```squirrel
void function OnTest()
{
	printt( "button pressed" )
}

Flowstate_ModSettings_AddButton( "R5Flowstate.FlowstateSample", "Test button", OnTest )
```

<a id="Flowstate_ModSettings_AddCategory"></a>
### Flowstate_ModSettings_AddCategory

```
void Flowstate_ModSettings_AddCategory( string modId, string category )
```
- kind script; VM UI; family Flowstate; since s30.1; source `scripts/vscripts/sh_flowstate_api.gnut`

UI ModInit: adds a category heading row before the settings that follow for that mod.

```squirrel
Flowstate_ModSettings_AddCategory( "R5Flowstate.FlowstateSample", "General" )
```

<a id="Flowstate_ModSettings_AddColor"></a>
### Flowstate_ModSettings_AddColor

```
void Flowstate_ModSettings_AddColor( string modId, string conVar, string label )
```
- kind script; VM UI; family Flowstate; since s30.1; source `scripts/vscripts/sh_flowstate_api.gnut`

UI ModInit: shows a mod-owned ConVar as three 0-255 sliders and a preview. The value is stored as r g b in that order.

```squirrel
Flowstate_ModSettings_AddColor( "R5Flowstate.FlowstateSample", "fs_sample_color", "Accent" )
```

<a id="Flowstate_ModSettings_AddEnum"></a>
### Flowstate_ModSettings_AddEnum

```
void Flowstate_ModSettings_AddEnum( string modId, string conVar, string label, array<string> options )
```
- kind script; VM UI; family Flowstate; since s30.1; source `scripts/vscripts/sh_flowstate_api.gnut`

UI ModInit: shows a mod-owned ConVar as an enum row with 1 to 32 options of 48 bytes. The stored value is the option index.

```squirrel
Flowstate_ModSettings_AddEnum( "R5Flowstate.FlowstateSample", "fs_sample_mode", "Mode", [ "Fast", "Normal", "Slow" ] )
```

<a id="Flowstate_ModSettings_AddSlider"></a>
### Flowstate_ModSettings_AddSlider

```
void Flowstate_ModSettings_AddSlider( string modId, string conVar, string label, float minValue, float maxValue, float step )
```
- kind script; VM UI; family Flowstate; since s30.1; source `scripts/vscripts/sh_flowstate_api.gnut`

UI ModInit: shows a mod-owned ConVar as a slider with finite minValue < maxValue and step > 0. Values clamp and snap to the step.

```squirrel
Flowstate_ModSettings_AddSlider( "R5Flowstate.FlowstateSample", "fs_sample_rate", "Rate", 0.0, 1.0, 0.1 )
```

<a id="Flowstate_ModSettings_AddText"></a>
### Flowstate_ModSettings_AddText

```
void Flowstate_ModSettings_AddText( string modId, string conVar, string label )
```
- kind script; VM UI; family Flowstate; since s30.1; source `scripts/vscripts/sh_flowstate_api.gnut`

UI ModInit: shows a mod-owned ConVar as a text entry row. Quotes, control bytes and values over 512 bytes are refused.

```squirrel
Flowstate_ModSettings_AddText( "R5Flowstate.FlowstateSample", "fs_sample_announce", "Announcement" )
```

<a id="Flowstate_ModSettings_AddTitle"></a>
### Flowstate_ModSettings_AddTitle

```
void Flowstate_ModSettings_AddTitle( string modId, string title )
```
- kind script; VM UI; family Flowstate; since s30.1; source `scripts/vscripts/sh_flowstate_api.gnut`

UI ModInit: sets the display title for a mod's settings page. Mod text, not localized unless it starts with #.

```squirrel
Flowstate_ModSettings_AddTitle( "R5Flowstate.FlowstateSample", "Flowstate Sample" )
```

<a id="Flowstate_ModSettings_AddToggle"></a>
### Flowstate_ModSettings_AddToggle

```
void Flowstate_ModSettings_AddToggle( string modId, string conVar, string label )
```
- kind script; VM UI; family Flowstate; since s30.1; source `scripts/vscripts/sh_flowstate_api.gnut`

UI ModInit: shows a mod-owned ConVar as a toggle row. The ConVar must belong to modId or the call is refused and logged.

```squirrel
Flowstate_ModSettings_AddToggle( "R5Flowstate.FlowstateSample", "fs_sample_enabled", "Enabled" )
```

<a id="Flowstate_ModSettings_GetModTitle"></a>
### Flowstate_ModSettings_GetModTitle

```
string Flowstate_ModSettings_GetModTitle( string modId )
```
- kind script; VM UI; family Flowstate; since s30.1; source `scripts/vscripts/sh_flowstate_api.gnut`

Returns the title registered with Flowstate_ModSettings_AddTitle, else the mod's name, else the id.

```squirrel
string title = Flowstate_ModSettings_GetModTitle( "R5Flowstate.FlowstateSample" )
```

<a id="Flowstate_ModSettings_HasAny"></a>
### Flowstate_ModSettings_HasAny

```
bool Flowstate_ModSettings_HasAny(  )
```
- kind script; VM UI; family Flowstate; since s30.1; source `scripts/vscripts/sh_flowstate_api.gnut`

True when any enabled mod has a declared setting record or the UI script registered a row. Used to decide whether the MODS tab is shown.

```squirrel
if ( Flowstate_ModSettings_HasAny() )
	printt( "mod settings available" )
```

<a id="Flowstate_ModSettings_RowsForMod"></a>
### Flowstate_ModSettings_RowsForMod

```
array<FlowstateModSettingRow> Flowstate_ModSettings_RowsForMod( string modId )
```
- kind script; VM UI; family Flowstate; since s30.1; source `scripts/vscripts/sh_flowstate_api.gnut`

UI: returns the merged declared and script-registered rows for one mod, in display order.

```squirrel
foreach ( FlowstateModSettingRow row in Flowstate_ModSettings_RowsForMod( "R5Flowstate.FlowstateSample" ) )
	printt( row.conVar + " " + row.type )
```

<a id="Flowstate_ModSettings_RunButton"></a>
### Flowstate_ModSettings_RunButton

```
void Flowstate_ModSettings_RunButton( string buttonKey )
```
- kind script; VM UI; family Flowstate; since s30.1; source `scripts/vscripts/sh_flowstate_api.gnut`

Runs the callback registered for a button row key. Called by the MODS settings page on click; wraps the callback in try/catch.

```squirrel
Flowstate_ModSettings_RunButton( "R5Flowstate.FlowstateSample:1" )
```

<a id="Flowstate_MovementGym_ClassicMovement"></a>
### Flowstate_MovementGym_ClassicMovement

```
bool Flowstate_MovementGym_ClassicMovement(  )
```
- kind script; VM SERVER, CLIENT; family Flowstate; since s30.1; source `scripts/vscripts/gamemodes/fs_movementgym/sh_movement_gym.gnut`

Returns the flowstate_MovementGym_ClassicMovement playlist bool, default false.

```squirrel
bool classic = Flowstate_MovementGym_ClassicMovement()
```

<a id="Flowstate_MovementGym_ClassicMovement_AutoBHOP"></a>
### Flowstate_MovementGym_ClassicMovement_AutoBHOP

```
bool Flowstate_MovementGym_ClassicMovement_AutoBHOP(  )
```
- kind script; VM SERVER, CLIENT; family Flowstate; since s30.1; source `scripts/vscripts/gamemodes/fs_movementgym/sh_movement_gym.gnut`

Returns the flowstate_MovementGym_ClassicMovement_AutoBHOP playlist bool, default false.

```squirrel
bool bhop = Flowstate_MovementGym_ClassicMovement_AutoBHOP()
```

<a id="Flowstate_MovementGym_ClassicMovement_Type"></a>
### Flowstate_MovementGym_ClassicMovement_Type

```
int Flowstate_MovementGym_ClassicMovement_Type(  )
```
- kind script; VM SERVER, CLIENT; family Flowstate; since s30.1; source `scripts/vscripts/gamemodes/fs_movementgym/sh_movement_gym.gnut`

Returns the flowstate_MovementGym_ClassicMovement_Type playlist int, default 0.

```squirrel
int mode = Flowstate_MovementGym_ClassicMovement_Type()
```

<a id="FlowState_RingColor"></a>
### FlowState_RingColor

```
string FlowState_RingColor(  )
```
- kind script; VM SERVER, CLIENT, UI; family Flowstate; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_helpers.gnut`

<a id="FlowState_RoundTime"></a>
### FlowState_RoundTime

```
float FlowState_RoundTime(  )
```
- kind script; VM SERVER, CLIENT; family Flowstate; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_bridge.gnut`

<a id="Flowstate_SaveJSONFile"></a>
### Flowstate_SaveJSONFile

```
bool Flowstate_SaveJSONFile( string modId, string path, var value )
```
- kind script; VM SERVER, CLIENT, UI; family Flowstate; since s30.1; source `scripts/vscripts/sh_flowstate_api.gnut`

Encodes a value and writes it to the mod file area (same path rules and quota as ModFile_Write). Returns false on a bad value or refused path.

```squirrel
table state = { visits = 3 }
Flowstate_SaveJSONFile( FLOWSTATE_MOD_ID, "state.json", state )
```

<a id="Flowstate_SendAnnouncement"></a>
### Flowstate_SendAnnouncement

```
void Flowstate_SendAnnouncement( entity player, string title, string text = "", vector color = <1, 1, 1>, float duration = 5.0 )
```
- kind script; VM SERVER; family Flowstate; since s30.1; source `scripts/vscripts/sh_flowstate_ui.gnut`

Shows a stock announcement on one player's screen. Title 128 bytes, text 512, duration 0.5 to 60 finite, colour clamped. Rate limited 20 burst and 10 per second per player; bots and partial clients are skipped.

```squirrel
Flowstate_SendAnnouncement( player, "Round 1", "Fight!", <1, 0.8, 0.2>, 4.0 )
```

<a id="Flowstate_SendInfoMessage"></a>
### Flowstate_SendInfoMessage

```
void Flowstate_SendInfoMessage( entity player, string text, float duration = 4.0 )
```
- kind script; VM SERVER; family Flowstate; since s30.1; source `scripts/vscripts/sh_flowstate_ui.gnut`

Shows a short info line on one player's HUD. Text 512 bytes, duration 0.5 to 60 finite, rate limited per player.

```squirrel
Flowstate_SendInfoMessage( player, "You are spectating.", 3.0 )
```

<a id="Flowstate_SendLargeMessage"></a>
### Flowstate_SendLargeMessage

```
void Flowstate_SendLargeMessage( entity player, string title, string text, float duration = 8.0 )
```
- kind script; VM SERVER; family Flowstate; since s30.1; source `scripts/vscripts/sh_flowstate_ui.gnut`

Shows a large title and body message on one player's HUD. Title 128 bytes, text 512, duration 0.5 to 60 finite, rate limited per player.

```squirrel
Flowstate_SendLargeMessage( player, "Winner", "Better luck next round.", 8.0 )
```

<a id="Flowstate_SetStatusMessage"></a>
### Flowstate_SetStatusMessage

```
void Flowstate_SetStatusMessage( entity player, string id, string title, string text = "" )
```
- kind script; VM SERVER; family Flowstate; since s30.1; source `scripts/vscripts/sh_flowstate_ui.gnut`

Creates or edits one named status item on a player's HUD. Id is [a-z0-9_]{1,32}; up to 16 items per player. An unchanged title and text is not resent.

```squirrel
Flowstate_SetStatusMessage( player, "kills", "Kills", "3" )
```

<a id="Flowstate_ShowRespawnTimeUI"></a>
### Flowstate_ShowRespawnTimeUI

```
void Flowstate_ShowRespawnTimeUI( int t )
```
- kind script; VM CLIENT; family Flowstate; since s30.1; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_net.gnut`

CLIENT remote callback for the 1v1 respawn timer (registered with a -1 to 1200 int range); the current build leaves the body empty.

```squirrel
Flowstate_ShowRespawnTimeUI( 15 )
```

<a id="FlowState_TgiveDelay"></a>
### FlowState_TgiveDelay

```
float FlowState_TgiveDelay(  )
```
- kind script; VM SERVER, CLIENT, UI; family Flowstate; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_helpers.gnut`

<a id="FlowState_TgiveEnabled"></a>
### FlowState_TgiveEnabled

```
bool FlowState_TgiveEnabled(  )
```
- kind script; VM SERVER, CLIENT, UI; family Flowstate; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_helpers.gnut`

<a id="FlowState_Timer"></a>
### FlowState_Timer

```
bool FlowState_Timer(  )
```
- kind script; VM SERVER, CLIENT, UI; family Flowstate; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_helpers.gnut`

<a id="FlowstateAutospawnDummyLoop"></a>
### FlowstateAutospawnDummyLoop

```
void FlowstateAutospawnDummyLoop( entity player, vector origin, vector angles, int shieldLevel, float waitMin, float waitMax, bool smartHard = false )
```
- kind script; VM SERVER; family Flowstate; source `scripts/vscripts/ai/_ai_utility.gnut`
- Fixed-origin respawn loop; Lab strafers use their slot threads instead.

<a id="FlowstateChatMessage"></a>
### FlowstateChatMessage

```
struct FlowstateChatMessage
```
- kind script; VM SERVER; family Flowstate; struct; source `scripts/vscripts/sh_flowstate_chat.gnut`

```
entity player
string text
bool isTeam
bool blocked
```

<a id="FlowstateClientChatMessage"></a>
### FlowstateClientChatMessage

```
struct FlowstateClientChatMessage
```
- kind script; VM CLIENT; family Flowstate; struct; source `scripts/vscripts/sh_flowstate_chat.gnut`

```
int senderSlot
string senderName
string text
bool isTeam
bool isServer
bool isAdmin
bool blocked
```

<a id="FlowstateDummy_ApplyOwnerPrefs"></a>
### FlowstateDummy_ApplyOwnerPrefs

```
void FlowstateDummy_ApplyOwnerPrefs( entity player, entity npc )
```
- kind script; VM SERVER; family Flowstate; source `scripts/vscripts/ai/_ai_utility.gnut`
- Copies the owner's Lab slider prefs onto a fresh strafer.

<a id="FlowstateDummy_ConformToGround"></a>
### FlowstateDummy_ConformToGround

```
bool FlowstateDummy_ConformToGround( entity bot )
```
- kind script; VM SERVER; family Flowstate; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="FlowstateDummy_FaceTargetYawOnly"></a>
### FlowstateDummy_FaceTargetYawOnly

```
void FlowstateDummy_FaceTargetYawOnly( entity bot, entity target )
```
- kind script; VM SERVER; family Flowstate; source `scripts/vscripts/ai/_ai_utility.gnut`
- Yaw-only face -- keeps pitch/roll at 0 so the dummy stays upright on the ground. Skips tiny yaw snaps (SetAngles every brain tick hitch root-motion).

<a id="FlowstateDummy_GetSpeedMult"></a>
### FlowstateDummy_GetSpeedMult

```
float FlowstateDummy_GetSpeedMult( entity bot )
```
- kind script; VM SERVER; family Flowstate; source `scripts/vscripts/ai/_ai_utility.gnut`
- Lab strafer sliders. The mult lives on bot.ai so live strafe threads pick it up next iteration without a restart; the god flag gates the damage handlers.

<a id="FlowstateDummy_HoldStill"></a>
### FlowstateDummy_HoldStill

```
void FlowstateDummy_HoldStill( entity bot, entity target )
```
- kind script; VM SERVER; family Flowstate; source `scripts/vscripts/ai/_ai_utility.gnut`
- One idle beat facing the target, planted; strafe brains loop on it while static.

<a id="FlowstateDummy_IsDirBlocked"></a>
### FlowstateDummy_IsDirBlocked

```
bool FlowstateDummy_IsDirBlocked( entity bot, vector dir, float dist = FLOWSTATE_WALL_PROBE_DIST )
```
- kind script; VM SERVER; family Flowstate; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="FlowstateDummy_IsSideBlocked"></a>
### FlowstateDummy_IsSideBlocked

```
bool FlowstateDummy_IsSideBlocked( entity bot, int side )
```
- kind script; VM SERVER; family Flowstate; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="FlowstateDummy_IsStatic"></a>
### FlowstateDummy_IsStatic

```
bool FlowstateDummy_IsStatic( entity bot )
```
- kind script; VM SERVER; family Flowstate; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="FlowstateDummy_PickOpenSide"></a>
### FlowstateDummy_PickOpenSide

```
int FlowstateDummy_PickOpenSide( entity bot, int preferredSide )
```
- kind script; VM SERVER; family Flowstate; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="FlowstateDummy_PickStrafeDuration"></a>
### FlowstateDummy_PickStrafeDuration

```
float FlowstateDummy_PickStrafeDuration( entity bot, float defMin, float defMax )
```
- kind script; VM SERVER; family Flowstate; source `scripts/vscripts/ai/_ai_utility.gnut`
- Leg duration: the owner's strafe-time bounds when set, else the brain's own range.

<a id="FlowstateDummy_PlayActivityIfChanged"></a>
### FlowstateDummy_PlayActivityIfChanged

```
void FlowstateDummy_PlayActivityIfChanged( entity bot, string activity, float playbackRate = FLOWSTATE_STRAFE_SPEED, float blend = FLOWSTATE_ANIM_BLEND )
```
- kind script; VM SERVER; family Flowstate; source `scripts/vscripts/ai/_ai_utility.gnut`
- Only re-fire ScriptedPlay when activity changes. Always re-apply playback rate after (SetPlaybackRate is ignored/stale if we skip it when the act is already running). State: ServerAIStruct.flowstateLastAct / flowstateLastPlaybackRate

<a id="FlowstateDummy_PlayStrafeAct"></a>
### FlowstateDummy_PlayStrafeAct

```
bool FlowstateDummy_PlayStrafeAct( entity bot, string activity, float duration, float playbackRate = FLOWSTATE_STRAFE_SPEED, bool checkStuck = true )
```
- kind script; VM SERVER; family Flowstate; source `scripts/vscripts/ai/_ai_utility.gnut`
- true = finished duration, false = aborted early (stuck / invalid)

<a id="FlowstateDummy_RollCrouch"></a>
### FlowstateDummy_RollCrouch

```
bool FlowstateDummy_RollCrouch( entity bot, int brainPct )
```
- kind script; VM SERVER; family Flowstate; source `scripts/vscripts/ai/_ai_utility.gnut`
- brainPct is the pattern's own chance; On gives the normal brain one as well.

<a id="FlowstateDummy_SetCrouch"></a>
### FlowstateDummy_SetCrouch

```
void FlowstateDummy_SetCrouch( entity npc, int mode )
```
- kind script; VM SERVER; family Flowstate; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="FlowstateDummy_SetHard"></a>
### FlowstateDummy_SetHard

```
void FlowstateDummy_SetHard( entity npc, entity owner, bool hard )
```
- kind script; VM SERVER; family Flowstate; source `scripts/vscripts/ai/_ai_utility.gnut`
- Swaps a live strafer's brain; the pattern restart is clean (StopBotStrafe first).

<a id="FlowstateDummy_SetSpeedMult"></a>
### FlowstateDummy_SetSpeedMult

```
void FlowstateDummy_SetSpeedMult( entity npc, float mult )
```
- kind script; VM SERVER; family Flowstate; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="FlowstateDummy_SetStrafeWait"></a>
### FlowstateDummy_SetStrafeWait

```
void FlowstateDummy_SetStrafeWait( entity npc, float minSec, float maxSec )
```
- kind script; VM SERVER; family Flowstate; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="FlowstateDummy_SpawnAt"></a>
### FlowstateDummy_SpawnAt

```
entity FlowstateDummy_SpawnAt( entity player, vector origin, vector angles, int shieldLevel, float waitMin = FLOWSTATE_STRAFE_WAIT_MIN, float waitMax = FLOWSTATE_STRAFE_WAIT_MAX, bool smartHard = false, bool needSight = true )
```
- kind script; VM SERVER; family Flowstate; source `scripts/vscripts/ai/_ai_utility.gnut`
- needSight=false only for a spot the owner already proved visible when saving it.

<a id="FlowstateDummy_SpawnStrafer"></a>
### FlowstateDummy_SpawnStrafer

```
entity FlowstateDummy_SpawnStrafer( entity player, vector origin, vector angles, int shieldLevel, bool hard, bool needSight )
```
- kind script; VM SERVER; family Flowstate; source `scripts/vscripts/ai/_ai_utility.gnut`
- A Lab strafer slot's target. The owner's brain pick decides the pattern.

<a id="FlowstateDummy_UnstuckReverse"></a>
### FlowstateDummy_UnstuckReverse

```
int FlowstateDummy_UnstuckReverse( entity bot, int failedSide, entity target )
```
- kind script; VM SERVER; family Flowstate; source `scripts/vscripts/ai/_ai_utility.gnut`
- On stuck: short burst opposite the failed side (and prefer open wall probe).

<a id="FlowstateHard_CommitSide"></a>
### FlowstateHard_CommitSide

```
int FlowstateHard_CommitSide( entity bot, int preferredSide, entity target, bool crouch = false )
```
- kind script; VM SERVER; family Flowstate; source `scripts/vscripts/ai/_ai_utility.gnut`
- Long same-side commit to break short-range ADAD oscillation.

<a id="FlowstateHard_IsOscillating"></a>
### FlowstateHard_IsOscillating

```
bool FlowstateHard_IsOscillating( entity bot, vector windowOrigin, int flipStreak )
```
- kind script; VM SERVER; family Flowstate; source `scripts/vscripts/ai/_ai_utility.gnut`
- true when consecutive opposite flips + low net travel = place-buzz ADAD

<a id="FlowstateHard_PickPlaybackRate"></a>
### FlowstateHard_PickPlaybackRate

```
float FlowstateHard_PickPlaybackRate( entity bot )
```
- kind script; VM SERVER; family Flowstate; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="FlowstateHard_PickStrafeDuration"></a>
### FlowstateHard_PickStrafeDuration

```
float FlowstateHard_PickStrafeDuration( entity bot )
```
- kind script; VM SERVER; family Flowstate; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="FlowstateHard_SideAct"></a>
### FlowstateHard_SideAct

```
string FlowstateHard_SideAct( int side, bool crouch )
```
- kind script; VM SERVER; family Flowstate; source `scripts/vscripts/ai/_ai_utility.gnut`

<a id="FlowstateHard_TryDepthStep"></a>
### FlowstateHard_TryDepthStep

```
bool FlowstateHard_TryDepthStep( entity bot, float rate = FLOWSTATE_STRAFE_SPEED )
```
- kind script; VM SERVER; family Flowstate; source `scripts/vscripts/ai/_ai_utility.gnut`
- Depth step when pure L/R reverse is looping (wall corner / place-buzz). Returns true if a depth act ran (caller should reset flip/unstuck counters).

<a id="FlowstateModInfo"></a>
### FlowstateModInfo

```
struct FlowstateModInfo
```
- kind script; VM SERVER, CLIENT, UI; family Flowstate; struct; source `scripts/vscripts/sh_flowstate_api.gnut`

```
string id
string name
string version
string author
string realm
string state
bool enabled
bool hasScripts
int order
```

<a id="FlowstateModSettingRow"></a>
### FlowstateModSettingRow

```
struct FlowstateModSettingRow
```
- kind script; VM SERVER, CLIENT, UI; family Flowstate; struct; source `scripts/vscripts/sh_flowstate_api.gnut`

```
string modId
string conVar
string label
string category
string type
float minValue = 0.0
float maxValue = 0.0
float step = 0.0
bool hasMin = false
bool hasMax = false
string options = ""
string helpText = ""
string defaultValue = ""
int order = 0
bool isButton = false
string buttonKey = ""
```

<a id="FlowstateTracker_Finalize"></a>
### FlowstateTracker_Finalize

```
void FlowstateTracker_Finalize( string platformUid, bool unused )
```
- kind script; VM SERVER, CLIENT, UI; family Flowstate; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_helpers.gnut`

<a id="FS_FlowstateSettings"></a>
### FS_FlowstateSettings

```
struct FS_FlowstateSettings
```
- kind script; VM SERVER, CLIENT, UI; family Flowstate; struct; source `scripts/vscripts/gamemodes/fs_1v1/sh_fs_1v1_helpers.gnut`

```
bool ForceCharacter = false
bool is_halo_gamemode = false
bool RandomCharacterOnSpawn = false
bool GiveAllOpticsToPlayer = false
bool hackersVsPros = false
bool enable_afk_thread = true
bool enable_ping_kick = false
float aimassist_magnet_pc = 0.0
bool BattleLogEnable = false
bool BattleLog_Linux = false
string custom_match_ending_title = ""
string custom_match_ending_message = ""
bool end_match_message = true
bool rotate_map = false
string maplist = ""
float ring_radius_padding = 800.0
string Admins = ""
bool enable_oddball_gamemode = false
float default_ibmm_wait = 0.0
bool ReloadTacticalOnRespawn = false
bool ReloadUltimateOnRespawn = false
bool RandomHaloGuns = false
bool DroppodsOnPlayerConnected = false
bool EndlessFFAorTDM = false
int endgame_delay = 6
bool enable_global_chat = true
bool allow_cfgs = false
bool give_random_custom_models_toall = false
bool show_short_champion_screen = true
bool bIsRealisticMode = false
int give_weapon_stack_count_amount = 0
```

<a id="FS_IsFlowstatePlaylist"></a>
### FS_IsFlowstatePlaylist

```
bool FS_IsFlowstatePlaylist(  )
```
- kind script; VM SERVER, CLIENT, UI; family Flowstate; source `scripts/vscripts/gamemodes/global/sh_flowstate_core.gnut`

<a id="INIT_Flowstate_Localization_Strings"></a>
### INIT_Flowstate_Localization_Strings

```
void INIT_Flowstate_Localization_Strings(  )
```
- kind script; VM SERVER, CLIENT; family Flowstate; source `scripts/vscripts/sh_fs_local_msg.gnut`
- Order is fixed -- append only. Keys must exist in platform/localization. refs: what callers pass to LocalMsg / LocalEventMsg (#TOKEN form).

<a id="ServerCallback_ShowFlowstateDeathRecapNoSpectate"></a>
### ServerCallback_ShowFlowstateDeathRecapNoSpectate

```
void ServerCallback_ShowFlowstateDeathRecapNoSpectate(  )
```
- kind script; VM CLIENT; family Flowstate; source `scripts/vscripts/sh_remote_function_byref_stubs.gnut`
