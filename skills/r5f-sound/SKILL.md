---
name: r5f-sound
description: Make or port custom sounds for R5Flowstate Season 30 mods with the r5f CLI - hit sounds, headshot and kill sounds, weapon fire, UI, loops, new events for scripts. Use when asked to add, replace, port or debug a sound in a mod, to build a .mbnk sound bank from WAV files, or to find which stock sound event plays for something.
---

# Custom sounds for R5Flowstate mods

Read `cli/SOUND.md` in this kit first. It is the full reference. Do not write or edit bank files yourself.

1. Find what plays now. Run `r5f sound list <words>`, then `r5f sound list --weapon <file>`, then `r5f sound info <event>`.
2. For a sounds-only mod, run `r5f sound new <folder> --id Author.Name --from <wav folder>`. In an existing mod, run it without `--id`.
3. Edit `s30/<namespace>__sounds/sounds.json`. Every sound needs a `like` set to the stock event with the same job. For hit sounds, use patterns in `replaces`.
4. Run `r5f sound build <mod> --apply --json`. Fix every error and read every warning.
5. `r5f sound check <mod> --json` and `r5f mod check <mod> --json` must both report ok.
6. Tell the user to restart the client and how to test it. Tell them to run `modsystem_dump_overrides`.

You cannot hear the result. Say which sounds are untested, report the `matched_db` values, and ask the user how it sounds. Do not claim that it sounds right. Before you pack a sound, ask where it comes from. Ship only sounds the user made or may redistribute.
