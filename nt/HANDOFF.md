# Swords of Chaos (MUICHAOS.DLL) whole-DLL link — handoff

Status: **complete, byte-identical** (checked 2026-12-22, from a clean build with a new Wine prefix).

## Build

```
cd reconstructions/soc-nt-decomp/build/whole-dll
python3 -B build_exact.py            # full build with the faketime clock
python3 -B build_exact.py --no-clock # fast iteration, timestamp will differ
python3 -B diffs.py                  # first differing runs per section
```

## Result

- Reference: `/home/retroreverse/agent/wgmod/wg312-recovery/nt-module-registration/samples/swordschaos3nt__MUICHAOS.DLL`
  (its SHA-256 is the one frozen in `nt_manifest.json`). The `MUICHAOS.DLL` under
  `research/nextgen-bbs/linux-live/byo-all/soc/` is the 16-bit NE edition, not this target.
- Built: `muichaos.DLL`, 430,080 bytes
- SHA-256 (both): `c48d93acb0e591a186924267b41e4f90baf531842e2cf5ee311e6fa88f111421`
- `cmp -s` reference vs built: exit 0

| Region | Raw bytes | Differences |
|---|---:|---:|
| PE header | 1,536 | 0 |
| CODE | 388,096 | 0 |
| DATA | 14,848 | 0 |
| .idata | 3,072 | 0 |
| .edata | 3,584 | 0 |
| .reloc | 18,432 | 0 |

- PE timestamp 0x3acf2342 comes from the faketime clock. No post-link patching.

## How it is put together

- Compile: BC5 BCC32, `-c -3 -Od -k- -a4 -d -K -w- -DGCWINNT`, directly from `src/nt/*.C`.
  Unlike the other NT trees, no generated or edited source copies are needed.
- Link: **BC5** TLINK32 1.6.72 with its `C0D32.OBJ`, `CW32MTI.LIB`, `IMPORT32.LIB`, then by-name
  `wgserver.lib` and `galgsbl.lib`. Units are in `nt_manifest.json` order. The BC50 set
  (TLINK32 1.6.71) links too, but its startup object is 0x3C bytes shorter and moves all game code.
- DEF: `LIBRARY MUICHAOS` only; exports and their ordinals come from the `EXPORT` functions.
- Data: there are no separate data units. Initialized data and BSS come from the typed definitions
  in `src/nt` (mostly `MAJOR.C`; also the `flddef` tables in `FILEIO.C`, `SPELLS.H`, `STATS.H`) and
  from the string literals in each unit. Moving them to new units would change the DATA layout.
- `build_exact.py` stops if `src/nt` or `sdk` holds an inline-assembly token or a run of three
  hex byte values or escapes, or if `src/nt` holds an `unsigned char` array or an `unk_*`/`bss_*` name. Startup and runtime code come from Borland's own object and library.

## Type audit (2026-12-22)

This directory holds no C files; the audit covered the generators and, read-only, `src/nt` and `sdk`.
Nothing needed a new type. The only change is the stricter check in `build_exact.py` (8 bytes to 3).

| Item | Before | After |
|---|---:|---:|
| Runs of 3+ hex bytes or byte escapes | 0 | 0 |
| `unsigned char` arrays, `unk_*`/`bss_*` objects | 0 | 0 |
| Untyped `char` BSS | 0 | 0 |
| Opaque padding structs | 0 | 0 |

- The 7 `char` arrays in BSS are text: `temp_userid`, `word1`, `word2`, `str`, `name`, `notify_buf`, `prompt`.
- `room_struct` has the spare members `short unused[2]` and `char available[51]`; other records have
  `short available[n]`. These are the source's own names for spare record space and are in `src/`.

## Known messages

- TLINK32 warning: `Extern '_vfyadn' was not qualified with __import` (EDIT.C). It exits 0.
- The link log may hold a Wine "Unhandled division by zero" line. TLINK32 still exits 0 and the
  output is exact; the cause was not investigated.

## Remaining

- Nothing required. `RECONSTRUCTION.md` and `REMAINING.md` still say the whole DLL is not rebuilt;
  they were left alone.
- `src/`, `sdk/` and the reference DLL were not changed. No git commit was made.
