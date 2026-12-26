# S30 script API reference

## Family: dev (17 entries)

<a id="ClientCallback_PerformTraceRoute"></a>
### ClientCallback_PerformTraceRoute

```
void ClientCallback_PerformTraceRoute( entity client )
```
- kind script; VM SERVER; family dev; source `scripts/vscripts/dev/_traceroute.gnut`

<a id="DEV_RUI_TestFullScreenRui"></a>
### DEV_RUI_TestFullScreenRui

```
void DEV_RUI_TestFullScreenRui( string assetName = "" )
```
- kind script; VM UI; family dev; source `scripts/vscripts/dev/ui_rui_fullscreen_test.nut`

<a id="HeatMapStat"></a>
### HeatMapStat

```
void HeatMapStat( entity player, string heatmapType, vector position, array<int> values = [] )
```
- kind script; VM SERVER; family dev; source `scripts/vscripts/dev/_devstats.gnut`

<a id="InitRuiFullScreenTest"></a>
### InitRuiFullScreenTest

```
void InitRuiFullScreenTest( var menu )
```
- kind script; VM UI; family dev; source `scripts/vscripts/dev/ui_rui_fullscreen_test.nut`

<a id="NET_TraceRoute_BeginToAddress"></a>
### NET_TraceRoute_BeginToAddress

```
int NET_TraceRoute_BeginToAddress( string address )
```
- kind script; VM SERVER, CLIENT; family dev; source `scripts/vscripts/dev/_traceroute.gnut`

<a id="NET_TraceRoute_BeginToClient"></a>
### NET_TraceRoute_BeginToClient

```
int NET_TraceRoute_BeginToClient( entity client )
```
- kind script; VM SERVER; family dev; source `scripts/vscripts/dev/_traceroute.gnut`

<a id="NET_TraceRoute_BeginToServer"></a>
### NET_TraceRoute_BeginToServer

```
int NET_TraceRoute_BeginToServer(  )
```
- kind script; VM CLIENT; family dev; source `scripts/vscripts/dev/_traceroute.gnut`

<a id="NET_TraceRoute_End"></a>
### NET_TraceRoute_End

```
void NET_TraceRoute_End( int idx )
```
- kind script; VM SERVER, CLIENT; family dev; source `scripts/vscripts/dev/_traceroute.gnut`

<a id="NET_TraceRoute_Init"></a>
### NET_TraceRoute_Init

```
void NET_TraceRoute_Init(  )
```
- kind script; VM SERVER, CLIENT; family dev; source `scripts/vscripts/dev/_traceroute.gnut`

<a id="NET_TraceRoute_Print"></a>
### NET_TraceRoute_Print

```
void NET_TraceRoute_Print( int idx )
```
- kind script; VM SERVER, CLIENT; family dev; source `scripts/vscripts/dev/_traceroute.gnut`

<a id="NET_TraceRoute_ToJSON"></a>
### NET_TraceRoute_ToJSON

```
string NET_TraceRoute_ToJSON( int idx, entity player )
```
- kind script; VM SERVER, CLIENT; family dev; source `scripts/vscripts/dev/_traceroute.gnut`

<a id="RTKRuiFullScreenTest_OnDestroy"></a>
### RTKRuiFullScreenTest_OnDestroy

```
void RTKRuiFullScreenTest_OnDestroy( rtk_behavior self )
```
- kind script; VM UI; family dev; source `scripts/vscripts/dev/ui_rui_fullscreen_test.nut`

<a id="RTKRuiFullScreenTest_OnInitialize"></a>
### RTKRuiFullScreenTest_OnInitialize

```
void RTKRuiFullScreenTest_OnInitialize( rtk_behavior self )
```
- kind script; VM UI; family dev; source `scripts/vscripts/dev/ui_rui_fullscreen_test.nut`

<a id="RTKRuiFullScreenTest_Properties"></a>
### RTKRuiFullScreenTest_Properties

```
struct RTKRuiFullScreenTest_Properties
```
- kind script; VM UI; family dev; struct; source `scripts/vscripts/dev/ui_rui_fullscreen_test.nut`

```
rtk_behavior ruiBehavior
```

<a id="RTKRuiFullScreenTestData"></a>
### RTKRuiFullScreenTestData

```
struct RTKRuiFullScreenTestData
```
- kind script; VM UI; family dev; struct; source `scripts/vscripts/dev/ui_rui_fullscreen_test.nut`

```
asset ruiAssetPath
```

<a id="SvDevStats_LevelInit"></a>
### SvDevStats_LevelInit

```
void SvDevStats_LevelInit(  )
```
- kind script; VM SERVER; family dev; source `scripts/vscripts/dev/_devstats.gnut`

<a id="UICodeCallback_RunHeadless"></a>
### UICodeCallback_RunHeadless

```
void UICodeCallback_RunHeadless(  )
```
- kind script; VM UI; family dev; source `scripts/vscripts/dev/ui_headless.gnut`
