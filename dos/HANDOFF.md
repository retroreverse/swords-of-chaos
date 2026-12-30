# Swords of Chaos 4.17 (DOS) / build/whole-dll — HANDOFF (2026-12-22)

**Status: COMPLETE. `MUICHAOS.DLL` is byte-identical to the original.**

## Build

    cd reconstructions/forgejo-byte-exact/Swords_of_Chaos/build/whole-dll
    python3 build.py        # prepare.py -> RUN.BAT under headless dosbox-staging -> MUICHAOS.DLL (about 50 s)
    python3 compare.py      # NE segment diff; exit 0 only if identical
    cmp -s /home/retroreverse/agent/dedos/research/nextgen-bbs/linux-live/byo-all/soc/MUICHAOS.DLL MUICHAOS.DLL

The reference is the DLL in `byo-all/soc` (next to the game's data files), not this repository's
`BUILT/MUICHAOS.DLL`, which is itself a build result. Its hash is the one `SHA256.TXT` and `README.md`
give for the original; `prepare.py` stops if it changes.

## Result

| | bytes | SHA-256 |
|---|---|---|
| Reference | 713,378 | `3bd1bf4e337c74d1191ebc7c8e6d24309d83fe6a77e63b1808f1b6f939fd72b6` |
| Built | 713,378 | same; `cmp -s` exit 0 |

Header and NE tables: 0 of 3,584 bytes differ. Names, entries (141) and modules are equal.
60 of 60 segments: 0 differing bytes, relocation sets equal (26,999 stored records).

| Segments | Contents | File bytes | Differing |
|---|---|---|---|
| 1 | Phar Lap start-up, MATHH and BCH286 code | 3,183 | 0 |
| 2-26 | code of the 28 C files | 437,797 | 0 |
| 27 | MAJOR.C data (module block, variables, tables, strings) | 23,924 | 0 |
| 28-52 | data of the other objects | 5,203 | 0 |
| 53-59 | library data and the data group | 447 | 0 |
| 60 | stack | 0 in file | 0 |

28 objects, 0 compiler errors, 0 warnings; TLINK 0 errors, 0 warnings. `compare.py` prints every segment.

## Toolchain

`research/mbbs-62-td/toolchain/`: BCC 3.1 (`87c6dfba...`), TLINK 5.1 (`ab8b8b96...`), IMPLIB 1.0
(`ef489c6a...`) and `MATHH.LIB` from BC31; `C0PHDLL`, `FPDMY`, `PHAPI` and `BCH286` from RUN286/BC3/LIB.
SDK headers: `research/wg200-patches/work/base200/src`. Compiler options are the repository's own
`SRC/MAKDLL.CFG`, unchanged. The link line is `SRC/BUILD.LNK` with this pipeline's drive paths.

## Source and data

`RUN.BAT` compiles the 28 `.C` files straight from `SRC/`. Nothing is copied, generated or edited, and
no code reads the reference DLL except the hash check and `compare.py`.

No separate data files were made: the source already holds the data as readable typed C (`struct module`,
typed scalars, the `spell_info` struct table, string tables, screen templates as string literals), and
each object's strings must be compiled with its code to keep the original layout. There are no hex or
byte-dump arrays. Zero-filled variables are plain definitions, not `= {0}`: their layout (reverse order
of declaration, after the initialised ones) depends on being uninitialised.

The module's source has no `asm`, `__emit__` or register pseudo-variables, and nothing edits the DLL
after TLINK. Segments 1 and 53-60 come from the vendors' own object files and libraries.

## Files

- `prepare.py` writes `BUILD.LNK`, `INC.CFG`, `RUN.BAT`; `dos.py` runs DOSBox; `build.py` drives both.
- `compare.py`, `ne.py`: segment and relocation comparison.

## Remaining

Nothing for the DLL. The Annex (`SOC2`) and Worldgroup build branches, the key programs in `SRC/` and the
editor in `UTIL/` were out of scope and not built. The built DLL was not run in a BBS.

Not committed (by instruction). `SRC/`, the reference DLL and the toolchain were only read; a hash of
every file in the repository before and after the build shows no change.
