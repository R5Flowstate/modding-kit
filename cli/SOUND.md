# Custom sounds for Season 30 mods

You can use `r5f sound` to turn WAV files into a sound bank. The Season 30 client loads that bank from a mod. Use it to replace stock sounds (hit sounds, weapons, UI) or to add new ones that weapons and scripts play by name.

This guide lets a person or a coding agent do the whole job without hearing anything. Follow the steps in order. Every command also takes `--json`, which prints one JSON object with `ok` and, on failure, `error`.

## Quick start: replace the hit sounds

```
r5f sound new work\HitSounds --id Yourname.HitSounds --from C:\my_wavs --game "D:\Games\R5Flowstate S30"
   ... edit work\HitSounds\s30\yourname_hitsounds__sounds\sounds.json ...
r5f sound build work\HitSounds --apply
r5f sound check work\HitSounds
r5f mod check work\HitSounds
```

`--game` is the folder that holds the game's exe. You give it once and the tool remembers it (or set `R5F_GAME`). The tool only reads two files from it, `audio/ship/general.mbnk` and `audio/ship/audio.mprj`. It never changes the game.

`--id` makes a new sounds-only mod with no scripts and `"realm" "client"`. Leave it out to add sounds to a mod you already have. Files named `hit_1`, `hit_2` become one sound with random variants. Without `--from` you get an example to fill in.

## How it fits together

- An **event** is a name the game plays, such as `flesh_bulletimpact_1p_vs_3p`. Case does not matter.
- A **bank** holds events and samples. It is a set of `.mbnk` + `.mstr` files in `<mod>/audio/ship/`. The stock bank is `general`.
- An event plays all of its **Starts** at once. A Start holds the mix settings: bus (volume slider, ducking, reverb), priority, distance falloff, voice limit, loop, and fades.
- A Start plays all of its **layers** at once. A layer holds one or more files and picks one at random each time. It never picks the same one twice in a row.
- `like` copies every mix setting from a stock Start, and that is why each sound needs one. A sound with the wrong bus or priority is cut off, ignores the volume sliders, or is heard across the whole map.
- Only the client mixes sound. A server sends the event's name, so a server script can play a mod's event. The player hears it only if their client has the mod.

Source files live in `<mod>/s30/<namespace>__sounds/`. The game ignores that folder and packing leaves it out, so the WAVs are not shipped twice. `<namespace>` is the mod id in lowercase with `.` as `_`. For example, `Yourname.HitSounds` is `yourname_hitsounds`. Every event gets the prefix `<namespace>__`.

## sounds.json

Use this file to list each sound, its files, and the stock event whose mix it copies. This example defines one sound named `hit` from three files and replaces two stock events.

```json
{
  "version": 1,
  "bank": "sounds",
  "sounds": {
    "hit": {
      "files": ["hit_1.wav", "hit_2.wav", "hit_3.wav"],
      "like": "flesh_bulletimpact_1p_vs_3p",
      "volume": 0,
      "replaces": ["flesh_bulletimpact_1p_vs_3p", "flesh_heavy_bulletimpact_1p_vs_3p"]
    }
  }
}
```

This makes the event `yourname_hitsounds__hit`.

| Key | Meaning |
|---|---|
| `files` | One or more files, relative to this folder. More than one gives a random pick |
| `like` | Stock event whose mix is copied. Usually the event you replace |
| `volume` | dB, -60 to 20. 0 is as loud as the `like` event (see Loudness) |
| `match` | `false` turns loudness matching off. `volume` is then added to the stock gain |
| `replaces` | Stock events that should play this one, by name or pattern (`flesh_*headshot*_1p_vs_3p`). Up to 64 per mod. A name wins over a pattern, and an earlier pattern wins over a later one |
| `like_start` | Which Start of `like` to copy, from `r5f sound info`. Default: the first without a condition |
| `keep_condition` | `true` keeps the stock rule for when that Start plays. `false` always plays |
| `loop` | `true` repeats until stopped. `false` plays once. Default: as in `like` |
| `pitch` | 0.25 to 4, multiplies the stock pitch |
| `cooldown_ms` | Shortest time between two plays |
| `max_voices` | How many can play at once from this Start |
| `fade_in_ms`, `fade_out_ms` | Fades at start and stop |
| `radius` | Units at which the game stops playing the event at all. Default: as in `like` |
| `layers` | Instead of `files`: `[{"files": [...], "volume": 0}, ...]`, all heard together |
| `starts` | Instead of `files`: a list of Starts, each with its own `like`, files and settings |
| `note` | Ignored. For you |

Unknown keys are errors, so a typo never passes silently. `bank` can stay `sounds`. The full bank name is `<namespace>__<bank>` and must be 38 characters or less.

## Files

- Best: WAV, 48000 Hz, 16 bit. The tool converts 8, 16, 24, 32 bit and float WAV. The game plays these rates: 8000, 11025, 16000, 22050, 24000, 32000, 44100, 48000.
- FLAC, OGG, MP3, M4A, OPUS, AIFF and other rates are converted when `ffmpeg` is installed.
- Use mono for anything placed in the world (3p, impacts, props). Use stereo for first person, UI and music.
- Trim silence at the start. 40 ms before the sound begins is already felt on a hit sound, and the build warns.
- Loops must join without a click. Cut at a zero crossing. The whole file repeats.
- Files over 1 MB are streamed. There is nothing to set.
- WAV data is stored uncompressed, about 5.8 MB per minute mono. Use mono and short tails to keep the mod small.

## Loudness

The tool matches loudness for you, so you do not have to judge volume from a file. `sound_levels.json` holds how loud each stock event is, measured as its loudest 100 ms. The build measures your files the same way and adjusts them until they are as loud as the `like` Start. `volume` is added on top. The build prints what it did, for example `matched -4.2 dB`.

- `volume: 3` is clearly louder than stock. `volume: -6` is about half as loud.
- "loudness is unknown" means the stock event is a long loop, music or voice. Check that one in game.
- "stays quieter" means your file already peaks as high as the stock sound. Short clicks do this. Compress it, make it longer or layer it. More `volume` only distorts.
- "limited to 24 dB" means the file is far too quiet or too loud. Normalize it to about -1 dB peak and build again.

## Finding the event to replace

Use these commands to find the stock event you want to replace or copy.

```
r5f sound list flesh headshot 1p_vs_3p        every word must be in the name
r5f sound list r97 --without old              leave names out
r5f sound list --weapon mp_weapon_r97         what a weapon file plays, with the key that plays it
r5f sound info flesh_bulletimpact_1p_vs_3p    Starts, layers, sample names, lengths, loudness
```

Of the 138,000 stock events, 90,000 are voice lines starting with `diag_`.

Name endings tell you who hears the sound. `_1p` means you hear your own action, and `_3p` means others hear it. `1p_vs_3p` means **you hit someone**. `3p_vs_1p` means you were hit, and `3p_vs_3p` means someone else was hit.

### Hit sounds

Hit sounds are spread over about 50 events, one per ammo type, hit zone and target material. That is what you hear when you hit a player. Use patterns, or some weapons keep the stock sound.

```json
"hit":      { "files": ["hit_1.wav", "hit_2.wav"], "like": "flesh_bulletimpact_1p_vs_3p",
              "replaces": ["flesh_*bulletimpact_1p_vs_3p", "flesh_bulletimpact_unshieldeddmg_1p_vs_3p",
                           "android_*bulletimpact_1p_vs_3p", "android_light_bulletimpact_unshieldeddmg_1p_vs_3p"] },
"headshot": { "files": ["headshot.wav"], "like": "flesh_light_bulletimpact_headshot_1p_vs_3p",
              "replaces": ["flesh_*headshot_1p_vs_3p", "android_*headshot_1p_vs_3p"] },
"knock":    { "files": ["knock.wav"], "like": "flesh_bulletimpact_downedshot_1p_vs_3p",
              "replaces": ["flesh_bulletimpact_downedshot_1p_vs_3p"] },
"kill":     { "files": ["kill.wav"], "like": "flesh_bulletimpact_killshot_1p_vs_3p",
              "replaces": ["flesh_*killshot_1p_vs_3p", "android_*killshot_1p_vs_3p"] }
```

| Part of the name | Meaning |
|---|---|
| `flesh`, `android` | What was hit. `android` is the metal surface (robotic targets) |
| `headshot`, `killshot`, `downedshot` | Headshot, kill, knockdown |
| `unshieldeddmg` | Hit without a shield left |
| `light`, `heavy`, `shotgun`, `energy`, `ballistic`, `lstar`, `vantage`, `chargerifle` | Ammo or weapon |
| `arrowimpact`, `throwingknifeImpact` | Bow, throwing knife |
| `Mythic...` | A reactive weapon skin |

The meanings are read from the event names. See the full list with `r5f sound list 1p_vs_3p flesh` and `... android`. Look at the stock event before you replace it. A killshot has three Starts (impact, bass, UI chime), and your event replaces all three.

### Weapons

Use `r5f sound list --weapon <file>` to print each event with its key. Automatic weapons do not play one sound per shot.

| Key | Role |
|---|---|
| `burst_or_looping_fire_sound_start_1p` | First shot |
| `burst_or_looping_fire_sound_middle_1p` | Loop while firing. It needs `loop: true` and a file cut to the fire rate |
| `burst_or_looping_fire_sound_end_1p` | Tail when you let go |
| `fire_sound_1_player_1p`, `fire_sound_2_player_1p` | Every shot, for semi-automatic weapons and extra layers |
| `..._3p`, `..._npc` | The same for other listeners |

Reload, draw and inspect sounds are mostly fired by animations, not by the weapon file. Find them by name with `r5f sound list r97 reload`.

For your own weapon (a new weapon file in a mod), write your event names straight into its keys instead of using `replaces`.

## Replacing and playing

**Replace.** `r5f sound build --apply` writes this into `mod.vdf` (without `--apply` it prints it):

```
	"Overrides"
	{
		"sounds"
		{
			"flesh_bulletimpact_1p_vs_3p"	"yourname_hitsounds__hit"
		}
	}
```

It only touches the `sounds` block inside `Overrides`. By hand, never add a second block with the same name.

**Realm decides where it works.** `"realm" "client"` works on every server. A `"both"` mod is switched off while the player is on a server that does not run it. Use `client` for hit sounds and other pure replacements, and `both` when server scripts or weapons belong to the mod. A server can still refuse extra mods with `sv_modPolicy`.

If two enabled mods replace the same event, neither applies and the stock sound plays.

**Play from scripts.** Use the event name like any stock event:

```
EmitSoundOnEntity( player, "yourname_mod__alarm" )                       // server or client, everyone nearby
EmitSoundOnEntityOnlyToPlayer( player, player, "yourname_mod__alarm" )   // server, one player
EmitSoundAtPosition( TEAM_ANY, origin, "yourname_mod__alarm" )           // server
EmitUISound( "yourname_mod__click" )                                     // client and UI
StopSoundOnEntity( player, "yourname_mod__alarm" )                       // a looping sound plays until this
```

## Porting a sound from another game or season

1. Get the samples as WAV. For other Apex seasons, RSX opens `.mbnk` files and exports samples.
2. List what the original plays: its layers (heard together) and variants (random pick). Sample names tell you which is which. `_01` and `_02` are variants. `mech`, `body`, `tail`, `sub` and `sweetener` are layers.
3. Find the stock event with the same job here (`r5f sound list`) and use it as `like`. Bus and priority numbers from another season or game mean nothing here. Never carry them over.
4. Variants go in one `files` list. Layers go in `layers`. Parts that need different mix settings go in `starts`, each with its own `like` and `like_start`. Examples are a close shot and a distant shot, or an indoor and an outdoor tail.
5. Make the first person and third person versions as two sounds, with `_1p` and `_3p` stock events as `like`.
6. Build, then compare `r5f sound info <stock event>` with your plan. It should have the same number of layers and similar lengths.

```json
"rifle_fire_3p": {
  "starts": [
    { "like": "weapon_r97_secondshot_1p", "layers": [ { "files": ["body_01.wav", "body_02.wav"] },
                                                      { "files": ["mech.wav"], "volume": -8 } ] },
    { "like": "weapon_r97_fire_last_3p", "files": ["tail.wav"] }
  ]
}
```

Conditions: a stock Start may play only indoors, only for enemies, and so on. `r5f sound info` shows `only when: <name>`. Copying such a Start asks you to choose. `keep_condition: true` gives the same rule, and `false` always plays it. Choosing `false` for several of them stacks sounds that were never meant to play together.

Ship only sounds you made or may redistribute. Exported game audio belongs to its owner.

## Testing in game

Sound banks are read when the client starts, so **restart the client after every build.** Link the mod with `r5f mod dev <mod> --link <profile>` first. Then run these in the client console:

```
modsystem_dump_overrides     every override with its state: active, stock in use, conflict, refused
moddev_dump                  mods that loaded (needs -moddev)
```

Lines to look for in the client log:

| Log line | Meaning |
|---|---|
| `[MILES-BANK] bank '<bank>' index N` | The bank loaded. N is assigned by the game. Any number is fine |
| `[MILES-BANK] ... build tag differs from audio.mprj` | Built from another game version. Build again |
| `[MILES-BANK] ... missing or not the language stub` | A `.mstr` file is missing. Ship every file the build wrote |
| `[MILES-BANK] ... has the fixed index N, already used` | Bank from an old tool. Build it with `r5f sound` |
| `[MILES-BANK] ... slots are in use` | 14 mods with sounds are the limit |
| `[MILES-BANK] ... event 0 is not the empty event` | Bank from an old tool. Build it with `r5f sound` |
| `[SND-OVERRIDE] '<stock>' plays '<yours>'` | Your sound played (first time only, and needs `-moddev`) |
| `[SND-OVERRIDE] ... event not in a loaded bank` | The name in `mod.vdf` has a typo, or the bank did not load |
| `[MOD-OWN] ... outside its namespace` | A file in the mod is not named `<namespace>__...`. The whole mod is off |
| `[MOD-OVERRIDE] conflict sounds ...` | Another enabled mod replaces the same event |

Launch with `-sdk_miles_stock` to run with stock sounds only and compare.

| You hear | Cause |
|---|---|
| Stock sound | `modsystem_dump_overrides` says why. Also check the realm and that you restarted |
| Nothing | Wrong `like` (voice limit or condition), or a silent file |
| It cuts off or drops out | `max_voices` too low, or a `like` from another kind of sound |
| Heard everywhere at full volume | `like` is a 1p or UI event with no distance falloff. Use a 3p one |
| Too late | Silence at the start of the file |
| It never stops | `loop` is on and nothing stops it |
| Both sounds | The stock action plays a second event. Check `r5f sound list --weapon` |

## Rules worth knowing

- Do not edit bank files by hand, and do not convert banks from other seasons. The format differs and a wrong value can stop the game. Build from WAVs.
- `r5f sound build` checks the finished bank before it writes anything into the mod. `r5f sound check` runs the same checks later, plus `mod.vdf`.
- The game can move banks from this tool to a free slot. Clients older than that feature use a slot derived from the bank name. They skip the bank if another one has it.
- A mod can hold more than one bank by building with a different `bank` name, but each one uses a slot. One is enough.
- Renaming `bank` leaves the old files in `audio/ship`. Delete them. The build reminds you.
- Voice lines, reverb and effect chains, and ducking other sounds are not supported.
