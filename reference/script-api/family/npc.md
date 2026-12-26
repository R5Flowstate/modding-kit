# S30 script API reference

## Family: npc (24 entries)

<a id="CloneNPCAssets"></a>
### CloneNPCAssets

```
void CloneNPCAssets( int npcType, int sourceNpcType )
```
- kind script; VM CLIENT; family npc; source `scripts/vscripts/npc/npc_assets.nut`

<a id="DEV_Tropics_NPCCampAnalysis"></a>
### DEV_Tropics_NPCCampAnalysis

```
void DEV_Tropics_NPCCampAnalysis( float timeout = 60 )
```
- kind script; VM SERVER; family npc; source `scripts/vscripts/npc/_dev_npc_camp_registry.nut`

<a id="DEV_Tropics_RegisterNPCCamp"></a>
### DEV_Tropics_RegisterNPCCamp

```
void DEV_Tropics_RegisterNPCCamp( vector origin, int npcType, float range, float cullingRadius )
```
- kind script; VM SERVER; family npc; source `scripts/vscripts/npc/_dev_npc_camp_registry.nut`

<a id="eNPC"></a>
### eNPC

```
enum eNPC
```
- kind script; VM SERVER, CLIENT, UI; family npc; enum; source `scripts/vscripts/npc/npc_assets.nut`

```
PROWLER
DIRE_PROWLER
SPECTRE
DEATH_SPECTRE
SHOTGUN_SPECTRE
SPIDER_JUNGLE
MARVIN
_count
```

<a id="eNPCAsset"></a>
### eNPCAsset

```
enum eNPCAsset
```
- kind script; VM CLIENT; family npc; enum; source `scripts/vscripts/npc/npc_assets.nut`; differs between VMs

```
BODY
BODY_PRIME
HATCH
HATCH_PRIME
GIB_PIECE_0
GIB_PIECE_1
GIB_PIECE_2
GIB_PIECE_3
GIB_PIECE_4
_model_end
WEAPON_0
WEAPON_1
WEAPON_GRENADE
WEAPON_TACTICAL
WEAPON_ORDNANCE
WEAPON_DEFENSIVE
WEAPON_MELEE
WEAPON_ULTIMATE_0
WEAPON_ULTIMATE_1
WEAPON_ULTIMATE_2
_weapon_end
_count
```

<a id="eNPCAsset"></a>
### eNPCAsset

```
enum eNPCAsset
```
- kind script; VM SERVER; family npc; enum; source `scripts/vscripts/npc/npc_assets.nut`; differs between VMs

```
BODY
BODY_PRIME
HATCH
HATCH_PRIME
GIB_PIECE_0
GIB_PIECE_1
GIB_PIECE_2
GIB_PIECE_3
GIB_PIECE_4
_model_end
WEAPON_0
WEAPON_1
WEAPON_GRENADE
WEAPON_TACTICAL
WEAPON_ORDNANCE
WEAPON_DEFENSIVE
WEAPON_MELEE
WEAPON_ULTIMATE_0
WEAPON_ULTIMATE_1
WEAPON_ULTIMATE_2
_weapon_end
WEAPON_OFFHAND
_count
```

<a id="GetNPCAsset"></a>
### GetNPCAsset

```
asset GetNPCAsset( int npcType, int npcAssetType )
```
- kind script; VM SERVER, CLIENT; family npc; source `scripts/vscripts/npc/npc_assets.nut`

<a id="IsNPCSpawningEnabled"></a>
### IsNPCSpawningEnabled

```
bool IsNPCSpawningEnabled(  )
```
- kind script; VM CLIENT; family npc; source `scripts/vscripts/npc/sh_npcs.gnut`

<a id="IsPrefixPattern"></a>
### IsPrefixPattern

```
bool IsPrefixPattern( string npcTypeStr )
```
- kind script; VM CLIENT; family npc; source `scripts/vscripts/npc/sh_npcs.gnut`

<a id="NPC_TYPE_INVALID"></a>
### NPC_TYPE_INVALID

```
const int NPC_TYPE_INVALID = -2
```
- kind script; VM CLIENT; family npc; const; source `scripts/vscripts/npc/sh_npcs.gnut`

<a id="NPC_TYPE_PREFIX"></a>
### NPC_TYPE_PREFIX

```
const int NPC_TYPE_PREFIX = -3
```
- kind script; VM CLIENT; family npc; const; source `scripts/vscripts/npc/sh_npcs.gnut`

<a id="NPC_TYPE_WILDCARD"></a>
### NPC_TYPE_WILDCARD

```
const int NPC_TYPE_WILDCARD = -1
```
- kind script; VM CLIENT; family npc; const; source `scripts/vscripts/npc/sh_npcs.gnut`

<a id="NPCPrecache_AllNPCTypes"></a>
### NPCPrecache_AllNPCTypes

```
void NPCPrecache_AllNPCTypes(  )
```
- kind script; VM SERVER; family npc; source `scripts/vscripts/npc/npc_precache_all.nut`

<a id="NPCPrecache_Marvin"></a>
### NPCPrecache_Marvin

```
void NPCPrecache_Marvin(  )
```
- kind script; VM SERVER, CLIENT; family npc; source `scripts/vscripts/npc/npc_precache_marvin.nut`

<a id="NPCPrecache_Nessie"></a>
### NPCPrecache_Nessie

```
void NPCPrecache_Nessie(  )
```
- kind script; VM SERVER, CLIENT; family npc; source `scripts/vscripts/npc/npc_precache_nessie.nut`

<a id="NPCPrecache_Prowler"></a>
### NPCPrecache_Prowler

```
void NPCPrecache_Prowler(  )
```
- kind script; VM SERVER; family npc; source `scripts/vscripts/npc/npc_precache_prowler.nut`

<a id="NPCPrecache_Spectre"></a>
### NPCPrecache_Spectre

```
void NPCPrecache_Spectre(  )
```
- kind script; VM SERVER; family npc; source `scripts/vscripts/npc/npc_precache_spectre.nut`

<a id="NPCPrecache_Spider_Jungle"></a>
### NPCPrecache_Spider_Jungle

```
void NPCPrecache_Spider_Jungle(  )
```
- kind script; VM SERVER; family npc; source `scripts/vscripts/npc/npc_precache_spider_jungle.nut`

<a id="NPCProwler_Init"></a>
### NPCProwler_Init

```
void NPCProwler_Init(  )
```
- kind script; VM CLIENT; family npc; source `scripts/vscripts/npc/npc_prowler.nut`

<a id="NPCs_Init"></a>
### NPCs_Init

```
void NPCs_Init(  )
```
- kind script; VM CLIENT; family npc; source `scripts/vscripts/npc/sh_npcs.gnut`

<a id="NPCSpectre_Init"></a>
### NPCSpectre_Init

```
void NPCSpectre_Init(  )
```
- kind script; VM CLIENT; family npc; source `scripts/vscripts/npc/npc_spectre.nut`

<a id="NPCSpiderJungle_Init"></a>
### NPCSpiderJungle_Init

```
void NPCSpiderJungle_Init(  )
```
- kind script; VM CLIENT; family npc; source `scripts/vscripts/npc/npc_spider_jungle.nut`

<a id="ParseNPCType"></a>
### ParseNPCType

```
int ParseNPCType( string npcTypeStr )
```
- kind script; VM CLIENT; family npc; source `scripts/vscripts/npc/sh_npcs.gnut`

<a id="SetNPCAsset"></a>
### SetNPCAsset

```
void SetNPCAsset( int npcType, int npcAssetType, asset theAsset )
```
- kind script; VM SERVER, CLIENT; family npc; source `scripts/vscripts/npc/npc_assets.nut`
