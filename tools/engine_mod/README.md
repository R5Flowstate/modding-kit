# Flowstate engine mod tools

Engine mods are native x64 DLLs. They run in the game client or on a dedicated server with the player's or host's permissions. They have no sandbox.

Safety rests on consent, exact file pinning, review for one-click installs, and clear attribution. Consent is the launcher switch and per-mod approval. File pinning is the sha256 and size in engine.json and the approvals file. Review is the signed plugin statement with tier "engine". A passed check does not make a mod safe.

## Package

To ship an engine mod, put it in a mod folder under `engine/<ns>__<name>/`. That folder holds `engine.json` and the DLLs it lists.

`engine.json` has these fields: `id`, `version`, `api` (1) and `products`. Each product is `client` and/or `server`, with `file`, `sha256`, `size` and `builds` = host exe TimeDateStamps. It can also have optional `extra` DLLs, each with `file`, `sha256` and `size`. All names are `file` in the package folder, with no paths.

Beside it go the listed DLLs, their optional `.pdb`, and `src/`. The DLLs are ordinary x64 DLLs with CRT, imports and exceptions inside the DLL allowed, 64 MiB max.

Export one function: `extern "C" __declspec(dllexport) bool FlowstateEngine_Init(const FlowstateEngineApi*, FlowstateEngineMod*)`. The tables are versioned C structs with a size field and are append-only. DllMain must do nothing.

The loader hashes through the open handle without write sharing. It checks the payload is the mapped file, refuses reparse points, and loads with `LOAD_LIBRARY_SEARCH_SYSTEM32` only. DLLs beside yours load only when `extra` lists them, in that order, and each one is approved with the mod.

## Tools

- `python tools/engine_mod/build.py <engine package> [--product client|server|both] [--builds a,b] [--out dir]` builds with MSVC against `headers/` only. It updates the `engine.json` hashes. Without `--product` it builds the products that `engine.json` lists.
- `python tools/engine_mod/check.py <mod folder or package>` validates the package the same way the CLI and launcher tests do.
- `template/CMakeLists.txt` is the CMake build.
- `headers/flowstate_engine.h` and `.hpp` are the public headers. A mod must build without the private SDK tree.

## Samples

The folder name must be the `id` in `engine.json`. Copy a sample to `<mod folder>/engine/<id>/` before you build it.

- `samples/a_server_convar`: a dedi hook plus a ConVar and a command. It logs `[FSTEST]` lines. Build with `--builds <r5apex_ds.exe TimeDateStamp>`, put the package in an enabled mod's `engine/`, approve its hash, and run the dedi headless.
- `samples/b_pair_client_server`: a client/server pair with a script native and a message. Messages reach the other half of the mod with the same id and version. `send` to a player who is still loading returns NOTFOUND, so keep it and try again. `read` works only inside the message event.
- `samples/c_two_hooks/first` and `second`: two mods hooking one SDK function.

## Hook safety

Do not hook a small leaf function. Callers compiled with link-time code generation can rely on registers that a leaf function leaves alone. A detour that changes the register footprint can then corrupt those callers. Hook a function that already saves and restores the full ABI state. Prefer an SDK function name lookup over a new pattern.

One engine function has one owner. The SDK detours the target once with a small stub and keeps a chain. Any number of mods can hook it in load order, and each `next` slot is updated atomically. Add hooks in Init. The first hook on a function rewrites its first bytes. Removing one only changes the chain.

Hooks added to functions the SDK already hooks are appended after the SDK chain, including after the dedi's shared-target link pass.

## Consent and pinning

Engine mods are off by default. The file `platform/plugins/engine_mods.json` is written by the launcher. It holds `{"v":1,"enabled":bool,"approvals":[{"id","version","product","sha256","date"}]}`. A missing or malformed file loads nothing. A changed file is not loaded, with one log line, and the launcher asks again.

Scripts, wasm plugins, mod cfg files, ModManager natives and servers cannot write that file or turn the switch on. `-no_engine_mods` turns all engine mods off. `-engine_dev <dir>` with `-devsdk` loads unapproved builds with a loud log line. `-engine_mods <json>` is the dedi operator's file.

Joining a server never downloads, approves or enables an engine mod. A required mod containing one sends the player to the launcher. An unapproved engine mod counts as missing.

## Servers and fairness

A client reports its engine mods in the `sdk_mods` UserInfo value. That value carries a separate list of engine mods as `e:<id>@<sha8>` tokens within its length cap. `sv_engine_mods` sets the server's rule. 0 refuses clients reporting any. 1 allows only those the server also runs, and is the default. 2 allows all.

This is self-reported and is not anti-cheat. Any session with an engine mod reports no stats.

## Crashes

The log and crash reports list loaded engine mods with version and hash prefix. A fault address or frame inside a mod DLL names that mod first. Reports with engine mods are marked `modded`. A fault inside a mod is not submitted to our crash service as ours.

A boot marker names the mod being started. If the game dies there, that exact hash is quarantined in `platform/plugins/engine_quarantine.json`. Once all have started, two starts in a row that do not reach the first frame quarantine all of them. Retry or remove them in the launcher.
