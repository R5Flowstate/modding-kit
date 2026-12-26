# Hop-up Sample

This is a worked example of a mod weapon that takes a new, mod-made hop-up. Copy this folder, rename the namespace, and change the rows.

- `scripts/weapons/cafe_hopupsample__r97.txt`: the weapon. Its `Mods` block holds every attachment it can take, including the new `cafe_hopupsample__hotmag` (at most 31 mods).
- `scripts/vscripts/cafe_hopupsample/`: `PrecacheWeapon` + `ModWeapon_Register` in every VM's `ModInit`.
- `datatable_append/survival_loot.csv`: the gun's own loot row (its slots include `hopup`) and the hop-up's loot row.
- `datatable_append/survival_weapon_mods.csv`: the hop-up's name, description, icons and slot.
- `datatable_append/weapon_attachment_matrix.csv`: the hop-up's name and slot. Mod guns need no column.

In game, with `sv_cheats 1`, `mod_weapon cafe_hopupsample__r97` gives the gun. `script SpawnGenericLoot( "cafe_hopupsample__hotmag", gp()[0].GetOrigin() + <64,0,16> )` run from the server console drops the hop-up.
