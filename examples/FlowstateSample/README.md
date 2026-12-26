# Flowstate Sample

A small server-only sample mod for R5Flowstate Season 30. It uses only the public Flowstate script API and declares one setting of each common kind.

## What it does

- On a player's first spawn, the mod asks a quick poll (`Ready to play?`) through the server-driven poll UI. The question, toggle and timeout are settings.
- `!stats` prints how many players have been seen and how they answered.
- `fs_sample_join_poll`, `fs_sample_poll_question` and `fs_sample_poll_seconds` appear on the MODS settings tab, with no UI script.

## Settings

| ConVar | Type | Default |
|---|---|---|
| `fs_sample_join_poll` | toggle | `1` |
| `fs_sample_poll_question` | text | `Ready to play?` |
| `fs_sample_poll_seconds` | slider 5..30 step 1 | `15` |

## Files

`scripts/vscripts/r5flowstate_flowstatesample/sv_flowstatesample.nut` runs in the SERVER VM and is the only script.
