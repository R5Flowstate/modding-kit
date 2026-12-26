# Vampire Rounds

Damage you deal heals you, first your health and then your shields. Every kill-feed line shows the victim as "(drained)" with a blood-red weapon icon.

Install it on the server and on every player's game.

## Server setting

| ConVar | Default | Meaning |
|---|---|---|
| `r5f_vampire_lifesteal` | `0.25` | Share of the damage dealt that heals the attacker (0 to 1). |

## How it works

The mod changes no game files. It declares two script wraps in `mod.vdf`:

- `CodeCallback_DamagePlayerOrNPC` on the server. The game's damage handling runs first. Then the attacker gets healed by a share of the damage that landed.
- `Obituary_Print_PlayerDeath` on the client. The mod edits the kill-feed line before the game draws it.

A wrap receives the game's function as its first argument (`orig`), followed by the original arguments. Its type is the target's `functionref`. Each parameter that has a default in the game is written with `= 0`. Other mods can wrap the same functions, and each wrap in the chain calls the next one.
