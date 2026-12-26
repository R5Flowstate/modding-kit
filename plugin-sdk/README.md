# Cafe plugin tools

Start with `GUIDE.md` to write a plugin. This file is the reference for the tools.

These tools build and check a Cafe plugin. They never run a script that shipped inside the plugin directory. The only inputs are `plugin.json` and `src/`.

A plugin is either a wasm module (`plugin.wasm`) or a native x64 DLL (`plugin.dll`). Both build from the same C sources. The contract header is `plugin-sdk/cafe_plugin.h`.

## Layout

To lay out a plugin, create `myplugin/plugin.json` and `myplugin/src/*.c`.

```
myplugin/plugin.json
myplugin/src/*.c
```

`plugin.json` is exactly these six keys, plus optional `hosts`:

```
id, version, tier, realm, api, caps[, hosts]
```

Rules:

- `id` matches `[a-z0-9_]{3,32}`.
- `version` is `MAJOR.MINOR.PATCH` with each number 1 to 6 digits.
- `tier` is `wasm` or `native`. The build command can override it.
- `realm` is `client`, `server`, or `both`.
- `api` is an integer from 1 through `CAFE_PLUGIN_API_VERSION` (2).
- `caps` is a list of at most 12 unique names from `log`, `convars`, `script`, `events`, `usercmd`, `entities`, `net`, `storage`, `files`, `timers`, `http`.
- No other keys are accepted.
- `hosts` (optional): a list of 0 to 8 lowercase hostnames, each matching `[a-z0-9.-]{1,64}`. No scheme, port, path, leading or trailing dot, `..`, `localhost`, `*.localhost`, `*.local`, or IP literal (all digits and dots). Required and non-empty when `http` is in `caps`. Absent or empty when it is not.
- `api` 2 is required when `caps` contains `files`, `timers` or `http`, or when the `hosts` key is present. `api` 1 plugins keep working unchanged.

The curated (Verified) list accepts up to 12 cap names from the same table. `http` cannot be put in a signed statement yet, because a statement has no `hosts` field. Verified plugins may use `files` and `timers` only with `api: 2`.

Allowed source files are `.c .cpp .h .hpp .inc .md .txt`. Anything else is refused.

The tree must stay under 4 MiB, 512 files, and 512 directories. Those caps are applied while the tree is walked. Junctions, symlinks, and any other reparse point are refused. Every allowed text file is scanned. The scan splices backslash-newlines first.

`#include` is recognized only outside comments and string or character literals, including raw strings. `.incbin`, `#embed`, `__asm`, `asm(`, and `asm volatile` are refused anywhere in that spliced text. A `#include` that is absolute, contains `..`, or is not a quoted or angle-bracket header is refused.

`source_sha256` is SHA-256 over a sorted manifest of those files (paths use `/`). Each line is `path`, a NUL, the decimal size, a NUL, the file SHA-256, and a newline.

## What the C file exports

Include `"cafe_plugin.h"` in your C file.

On wasm the header imports `cafe.<name>` and exports `cafe_<callback>`. `cafe_plugin_init` is required. The other callbacks are optional at runtime. This toolchain still needs a definition for each one so the module links. Return the default from the header when you do not handle that event.

On native, put `CAFE_NATIVE_ENTRY()` in exactly one `.c` file. That exports `CafePlugin_Init`. Do not call CRT functions (`printf`, `malloc`, `strlen`). The link is `/NODEFAULTLIB`. `cafe_crt.c` supplies `memset`, `memcpy`, `memmove`, `memcmp`, and `_fltused`.

Host calls are `cafe_<name>(...)`. Pointer arguments are paired with an explicit length. Keep every buffer you pass within a fixed cap.

`cafe_on_chat` returns 0 to block the message and 1 to allow it.

## Build

To build a plugin, run one of these commands:

```
python -I tools/build_plugin.py myplugin --toolchain <wasi-sdk-34> --out build/wasm --tier wasm
python -I tools/build_plugin.py myplugin --toolchain <wasi-sdk-34> --out build/native --tier native
```

Wasm uses pinned wasi-sdk-34. `VERSION` must match, and the Windows tarball sha256 recorded in `build_plugin.py` is checked when the archive sits next to the toolchain directory. Native uses the MSVC toolset of the newest Visual Studio install (vswhere), or `CAFE_VS_ROOT`.

Outputs are `plugin.wasm` or `plugin.dll`, and `build.json` with `id`, `version`, `tier`, `source_sha256`, `artifact_sha256`, `artifact_size`, `toolchain`, and `flags`. The matching checker runs before the command succeeds.

Wasm compile flags include `--target=wasm32-wasip1 -O2 -fno-exceptions -fno-rtti`. They also include prefix maps onto `/plugin`, and `-I`
only for `src/` plus a copy of `cafe_plugin.h`. Every depfile entry must stay inside `src/`, that copy, the wasi sysroot, or the compiler's own resource headers (the sysroot includes `stddef.h` from there). The link step passes `-mexec-model=reactor` (this clang accepts it when linking, and that is what selects the reactor runtime), `--no-entry`, `--strip-all`, `--max-memory=67108864`, and `--export-memory`.

Native compile flags include `/O2 /GS- /Gs999999 /Zl /Gy /Brepro`. Sources are compiled from a fixed relative layout with `/d1trimfile` so two builders that start from different directories emit the same bytes. `/showIncludes` is parsed and any include outside `src/`, the copied `cafe_plugin.h`, the MSVC include directory, or the UCRT include directory fails the build. Link flags include `/DLL /NOENTRY /NODEFAULTLIB /Brepro /OPT:REF /MACHINE:X64`.

## Checkers

Check a built plugin with the matching checker:

```
python -I tools/wasm_check.py plugin.wasm
python -I tools/pe_check.py plugin.dll
```

For wasm, the checker checks header and section bounds, capped LEB128, and imports only from `cafe` (the host list in the header) or a short `wasi_snapshot_preview1` allowlist. Each import must be a function whose type matches that list. No start section is allowed. It expects exports `memory` and `cafe_plugin_init`. `cafe_plugin_init` must be an in-range function of type `() -> i32`. A declared memory maximum is required and is at most 1024 pages. DataCount may precede Code.

The file is at most 8 MiB.

For native, the checker requires an x64 DLL with address of entry point 0 and import directory virtual address and size 0. It must have no delay import, no TLS, and exactly one export named `CafePlugin_Init`. That export's ordinal must be in range and its target must be a nonzero executable RVA. No section may be writable+executable. Resources must be VERSIONINFO only or none.

No `syscall` / `int 2e` may appear in executable sections. GS-segment loads are flagged. The file is at most 16 MiB.

Both exit 0 on success and print `error:` lines otherwise.

## Verification and signing

Signing keys and the statement tooling are held by R5Flowstate and are not part of this kit.

For the Verified list, two builders each build the source with this tool. Their `build.json` records must agree on `artifact_sha256`, `artifact_size`, and `source_sha256`, and on id, version, and tier. Verification builds are free of signing tools and keys.

For local testing use the Dev profile (`-plugin_dev`). For the Community lane, ship `plugin.wasm` next to `plugin.json` (see `GUIDE.md` section 8).

## Samples

`plugin-sdk/samples/chatfilter` is a server plugin. Its caps are `log`, `convars`, `script`, `events`, `storage`.

`cafe_plugin_init` registers convar `enabled` (default `1`), concommand `add`, and server script native `AddWord(string) -> bool`. It then loads storage key `words`. `cafe_on_chat` returns 0 when the message contains a listed word, ignoring ASCII case, and writes a log line. `add` and `AddWord` append a word and store the list back under `words`.

`plugin-sdk/samples/eventdemo` is the C reference. `plugin-sdk/samples/eventdemo_cpp` is the same plugin written against the C++17 header-only wrapper `cafe_plugin.hpp` (typed ConVar and entity handles, string views, bounded log formatting, callbacks). `plugin-sdk/samples/httpdemo` stages a header and makes a request to its declared host. All samples build as wasm or native.

`plugin_reload <id>` unloads a dev plugin and loads its new file. Run it from the server console or the local client, with `-moddev` or `-devsdk`, for `-plugin_dev` plugins only. See GUIDE.md section 10.

Plugins can find and message each other on the same realm with `plugin_find`, `plugin_send`, `plugin_message_from` and `plugin_message_read` plus the optional `on_plugin_message` export (max 1024 bytes, 64 queued per receiver).

Build a sample twice with `--tier wasm` and the wasm bytes match. `--tier native` does the same for the DLL (MSVC from the newest Visual Studio install, or set `CAFE_VS_ROOT`).

## Rust

`plugin-sdk/rust/template` is a `no_std` plugin for `wasm32-unknown-unknown`. It has bindings for the whole host table. Copy it, change the id in `plugin.json`, then run `cargo build --release`. Put `target/wasm32-unknown-unknown/release/plugin.wasm` beside `plugin.json` in a `-plugin_dev` folder. `rust/gen_bindings.py` writes `src/cafe.rs` from `cafe_plugin.h`.

Rust works in the dev lane only for now. Mods ship source, and the build service compiles C and C++.
