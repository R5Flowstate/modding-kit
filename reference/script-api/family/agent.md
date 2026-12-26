# S30 script API reference

## Family: agent (31 entries)

<a id="Agent_AbilityStorm"></a>
### Agent_AbilityStorm

```
void Agent_AbilityStorm( float tacticalEvery, float ultimateEvery )
```
- kind script; VM SERVER; family agent; source `scripts/vscripts/agent/sv_agent_api.nut`

<a id="Agent_AbilityStormStats"></a>
### Agent_AbilityStormStats

```
void Agent_AbilityStormStats(  )
```
- kind script; VM SERVER; family agent; source `scripts/vscripts/agent/sv_agent_api.nut`

<a id="Agent_Catalog"></a>
### Agent_Catalog

```
void Agent_Catalog( string kind )
```
- kind script; VM SERVER; family agent; source `scripts/vscripts/agent/sv_agent_api.nut`

<a id="Agent_EntityCensus"></a>
### Agent_EntityCensus

```
void Agent_EntityCensus( string className, int top = 20 )
```
- kind script; VM SERVER; family agent; source `scripts/vscripts/agent/sv_agent_api.nut`
- Live entities of one class grouped by effect name, parent and owner.

<a id="Agent_Events"></a>
### Agent_Events

```
void Agent_Events( int sinceSeq = 0 )
```
- kind script; VM SERVER; family agent; source `scripts/vscripts/agent/sv_agent_api.nut`

<a id="Agent_FindPlace"></a>
### Agent_FindPlace

```
void Agent_FindPlace( string query )
```
- kind script; VM SERVER; family agent; source `scripts/vscripts/agent/sv_agent_api.nut`

<a id="Agent_Give"></a>
### Agent_Give

```
void Agent_Give( string who, string ref, int count = 1 )
```
- kind script; VM SERVER; family agent; source `scripts/vscripts/agent/sv_agent_api.nut`

<a id="Agent_God"></a>
### Agent_God

```
void Agent_God( string who, bool enable )
```
- kind script; VM SERVER; family agent; source `scripts/vscripts/agent/sv_agent_api.nut`

<a id="Agent_Help"></a>
### Agent_Help

```
void Agent_Help(  )
```
- kind script; VM SERVER; family agent; source `scripts/vscripts/agent/sv_agent_api.nut`

<a id="Agent_Json"></a>
### Agent_Json

```
string Agent_Json( var v )
```
- kind script; VM SERVER, CLIENT; family agent; source `scripts/vscripts/agent/sh_agent_json.nut`

<a id="Agent_Kill"></a>
### Agent_Kill

```
void Agent_Kill( string who )
```
- kind script; VM SERVER; family agent; source `scripts/vscripts/agent/sv_agent_api.nut`

<a id="Agent_Look"></a>
### Agent_Look

```
void Agent_Look( string who, vector angles )
```
- kind script; VM SERVER; family agent; source `scripts/vscripts/agent/sv_agent_api.nut`

<a id="Agent_MixLoadouts"></a>
### Agent_MixLoadouts

```
void Agent_MixLoadouts( array<string> weapons, bool setLegends = true )
```
- kind script; VM SERVER; family agent; source `scripts/vscripts/agent/sv_agent_api.nut`

<a id="Agent_Noclip"></a>
### Agent_Noclip

```
void Agent_Noclip( string who, bool enable )
```
- kind script; VM SERVER; family agent; source `scripts/vscripts/agent/sv_agent_api.nut`

<a id="Agent_Places"></a>
### Agent_Places

```
void Agent_Places( string filter = "" )
```
- kind script; VM SERVER; family agent; source `scripts/vscripts/agent/sv_agent_api.nut`

<a id="Agent_Players"></a>
### Agent_Players

```
void Agent_Players(  )
```
- kind script; VM SERVER; family agent; source `scripts/vscripts/agent/sv_agent_api.nut`

<a id="Agent_Respawn"></a>
### Agent_Respawn

```
void Agent_Respawn( string who )
```
- kind script; VM SERVER; family agent; source `scripts/vscripts/agent/sv_agent_api.nut`

<a id="Agent_SavePlace"></a>
### Agent_SavePlace

```
void Agent_SavePlace( string name, string who = " " )
```
- kind script; VM SERVER; family agent; source `scripts/vscripts/agent/sv_agent_api.nut`

<a id="Agent_Say"></a>
### Agent_Say

```
void Agent_Say( string text, string who = " " )
```
- kind script; VM SERVER; family agent; source `scripts/vscripts/agent/sv_agent_api.nut`

<a id="Agent_SetHealth"></a>
### Agent_SetHealth

```
void Agent_SetHealth( string who, int health = -1, int shield = -1 )
```
- kind script; VM SERVER; family agent; source `scripts/vscripts/agent/sv_agent_api.nut`

<a id="Agent_SetLegend"></a>
### Agent_SetLegend

```
void Agent_SetLegend( string who, string legend )
```
- kind script; VM SERVER; family agent; source `scripts/vscripts/agent/sv_agent_api.nut`

<a id="Agent_SpawnBots"></a>
### Agent_SpawnBots

```
void Agent_SpawnBots( int count = 1 )
```
- kind script; VM SERVER; family agent; source `scripts/vscripts/agent/sv_agent_api.nut`

<a id="Agent_SpawnDummy"></a>
### Agent_SpawnDummy

```
void Agent_SpawnDummy( string where = " ", int count = 1, int shieldLevel = 0 )
```
- kind script; VM SERVER; family agent; source `scripts/vscripts/agent/sv_agent_api.nut`

<a id="Agent_SpawnProp"></a>
### Agent_SpawnProp

```
void Agent_SpawnProp( asset model, string where = " ", vector angles = <0, 0, 0> )
```
- kind script; VM SERVER; family agent; source `scripts/vscripts/agent/sv_agent_api.nut`

<a id="Agent_State"></a>
### Agent_State

```
void Agent_State(  )
```
- kind script; VM SERVER; family agent; source `scripts/vscripts/agent/sv_agent_api.nut`

<a id="Agent_TakeWeapons"></a>
### Agent_TakeWeapons

```
void Agent_TakeWeapons( string who )
```
- kind script; VM SERVER; family agent; source `scripts/vscripts/agent/sv_agent_api.nut`

<a id="Agent_Teleport"></a>
### Agent_Teleport

```
void Agent_Teleport( string who, string target )
```
- kind script; VM SERVER; family agent; source `scripts/vscripts/agent/sv_agent_api.nut`

<a id="Agent_TeleportTo"></a>
### Agent_TeleportTo

```
void Agent_TeleportTo( string who, vector origin, bool snapToGround = true )
```
- kind script; VM SERVER; family agent; source `scripts/vscripts/agent/sv_agent_api.nut`

<a id="Agent_Trace"></a>
### Agent_Trace

```
void Agent_Trace( string who = " ", float distance = 20000.0 )
```
- kind script; VM SERVER; family agent; source `scripts/vscripts/agent/sv_agent_api.nut`

<a id="AgentCl_Localize"></a>
### AgentCl_Localize

```
void AgentCl_Localize( array<string> tokens )
```
- kind script; VM CLIENT; family agent; source `scripts/vscripts/agent/cl_agent_api.nut`

<a id="AgentCl_State"></a>
### AgentCl_State

```
void AgentCl_State(  )
```
- kind script; VM CLIENT; family agent; source `scripts/vscripts/agent/cl_agent_api.nut`
