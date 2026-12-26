# S30 script API reference

## Family: agentlink (2 entries)

<a id="AgentLink_IsActive"></a>
### AgentLink_IsActive

```
bool AgentLink_IsActive(  )
```
- kind native; VM SERVER, CLIENT, UI; family agentlink; source `src/core_s30/platform/agent_link.cpp`
- True when the agent link is listening.

<a id="AgentLink_Reply"></a>
### AgentLink_Reply

```
bool AgentLink_Reply( string text )
```
- kind native; VM SERVER, CLIENT, UI; family agentlink; source `src/core_s30/platform/agent_link.cpp`
- Answers the agent request being run. Returns false outside one.
