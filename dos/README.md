# Swords of Chaos 4.17 (MUICHAOS.DLL): recovered source code

This package holds the C source code of MUICHAOS.DLL, "Swords of Chaos", a multi-player fantasy
adventure game for The Major BBS 6.x (the module's own text reads "Version 4.17"). It builds with the
period toolchain into a MUICHAOS.DLL that is **byte-for-byte identical to the original**:

* **The built DLL equals the original.** Both are 713,378 bytes with SHA-256
  `3bd1bf4e337c74d1191ebc7c8e6d24309d83fe6a77e63b1808f1b6f939fd72b6`.
* **All 525 functions compile to exactly the original's code.**
* **All of the module's data compiles to the original's bytes**: variables, their initial values
  and the string literals in their original order.
* **The linking is exact.** The executable header, every table, all 60 segments, the 141 exports,
  the 127 imported functions of four modules and all 26,999 relocations match, in the original's
  order.
* **The registration, activation and demonstration code is part of the source** and is as the
  original has it, with its checks unchanged. `RECOVERY.md` ("Registration, activation and
  demonstration code") says by purpose, inputs, location and effect what each of them does; the
  steps themselves are in the readable C.

The compiler matters: the original was built with Borland C++ 3.1. Built with the compiler of
Borland C++ 3.0 instead, only 7 of the 28 files give the original's code; Borland C++ 4.52 gives
the original's code for none of the 525 functions. `RECOVERY.md` shows how the original's code
identifies the compiler.

## Where the source comes from

The source is the module developer's own text for this release: 28 C files and five headers, with
the developer's own names for every function, record field, variable and parameter. The layout has
since been reformatted with clang-format (`.clang-format`: Google style, with braces added around
single-statement bodies); apart from that we changed nothing and added no comments other than the
marks on the changes below. Compiled with Borland C++ 3.1 and the build in this package, 27 of the 28 C files gave
the original's code exactly as the developer wrote them. `MAJOR.C` needed three small changes to give
the code of the released DLL, because the developer's text differs from the release in these three
places:

1. the notice that the start-up routine `init__muichaos` shows (one statement),
2. the call that reads the demonstration record in `Check_Validus`, which the original makes with
   the 6.x kernel's `obtbtv` (see "What the 6.x kit supplied" below), and
3. the user limits of the five lower activation levels in `Check_Validus`.

Each change is marked in the source with a short comment: `as in the 4.17 release` (the notice) or
`4.17 release value` (the five limits). The second is made in `HEADER.H`, after the SDK includes, with
a comment that says why, and not in `MAJOR.C`. `RECOVERY.md` ("How the source was checked") gives
the details. Every other line is the developer's text, unchanged.

## Activation codes

`Swords-of-Chaos-Activation-Codes.html` makes the activation codes of Swords of Chaos. Open it in any
web browser (double-click it); nothing has to be installed, and it works without an internet
connection. For a BBS registration number (8 digits, from the registration form) it shows the code
for each number of players the module accepts: five codes, each for its own number of players at a
time, and one with no player limit of its own. The sysop types the code into the `VALIDUS` option of
`MUICHAOS.MSG` ("SoC activation key") and restarts the BBS; the module checks the code when it
starts and then lets that many players be in the game at the same time, or fewer when the option
`MAXUSER` ("Maximum number of users allowed in SoC") is set lower. Without a code that belongs to
the system the game runs as a demonstration, and with the option left empty it lets no player in.

The page works the codes out with the same steps as `Check_Validus` in `SRC/MAJOR.C`, the plain
Major BBS build that this package builds. Each time it opens it checks itself against sample codes
made by that code and says so at the bottom of the page. For a registration number that the module
refuses whatever the code, the page says so and shows no code. Codes given out earlier for this
module stay valid: for a registration number the module accepts only these codes (in capitals or
small letters), one for each number of players, and the page shows exactly those.

## Contents

| Path | What it is |
|---|---|
| `Swords-of-Chaos-Activation-Codes.html` | Makes the activation code for each number of players for a BBS registration number (open it in a web browser) |
| `SRC/MAJOR.C`, `SRC/MERC.C`, `SRC/BANK.C`, `SRC/HELP.C`, `SRC/MAIL.C`, `SRC/OFFICES.C`, `SRC/UTIL.C`, `SRC/FILEIO.C`, `SRC/BAGS.C`, `SRC/CONTEXT.C`, `SRC/SERVER.C`, `SRC/FAME.C`, `SRC/TALK.C`, `SRC/QUEST.C`, `SRC/SUBS.C`, `SRC/MCOMBAT.C`, `SRC/GCOMBAT.C`, `SRC/MACROS.C`, `SRC/DEATH.C`, `SRC/MOVING.C`, `SRC/IPC.C`, `SRC/COMMAND.C`, `SRC/EDIT.C`, `SRC/COMBAT.C`, `SRC/MAGIC.C`, `SRC/DISPLAY.C`, `SRC/ITEMS.C`, `SRC/GUILDS.C` | The module's source, one file for each of the 28 objects of the original, 37,975 lines in all: 525 functions and the module's variables and texts. The files are listed in the order the original links them; `FILES.md` says what each one holds |
| `SRC/HEADER.H`, `SRC/GLOBALS.H`, `SRC/PROTO.H`, `SRC/SPELLS.H`, `SRC/STATS.H` | The shared headers: constants, macros and the 33 record layouts (`HEADER.H`, 1,776 lines), the declarations of the global variables, the prototypes, and two tables that `MAJOR.C` includes |
| `SRC/MUICHAOS.H` | Message and option numbers (1,831 names) of the module's `MUICHAOS.MSG`, as the module's distribution carries it |
| `SRC/MUICHAOS.DEF` | Module definition: the DLL name, its description and the start-up object's one export; the module's own 140 exports come from the `EXPORT` keyword in the source |
| `SRC/MAKDLL.CFG` | The compiler options the module was built with |
| `SRC/MAJORBBS.DEF`, `SRC/GALMSG.DEF`, `SRC/GALGSBL.DEF` | The export tables of the BBS kernel's libraries `MAJORBBS`, `GALMSG` and `GALGSBL`; the build turns each into an import library |
| `SRC/BUILD.BAT`, `SRC/BUILD.LNK` | The build: compile the 28 files, make the import libraries, link in the original's order |
| `SRC/MAKEFILE`, `SRC/CHAOS.LNK`, `SRC/SOC.LNK`, `SRC/README.TXT`, `SRC/ACTKEY.C`, `SRC/SOCKEY.C`, `SRC/WGKEY.C`, `SRC/SOCKEY3.C`, `UTIL/*` | The developer's own build files, four small activation-code programs and the source of the offline editor, copied unchanged. The build does not use them, they were not built or run for this package, and nothing about them is claimed (`FILES.md`) |
| `FILES.md` | What each file does |
| `FUNCTIONS.md` | Every function with its address in the original DLL |
| `RECOVERY.md` | How the source was checked, with the results per file |
| `BUILT/MUICHAOS.DLL`, `BUILT/MUICHAOS.MAP` | The DLL that `BUILD.BAT` produced from this source, and its link map, for reference |
| `SHA256.TXT` | SHA-256 hashes of every file in the package and of the original DLL |

The source files use DOS line ends (CR LF), as the SDK's own files do. The module's texts are in the
source as program data and are kept byte for byte; the status lines that the demonstration copy
writes when its period is over (in `Check_Validus`, `MAJOR.C`) carry contact details of the party
that distributed the game. The long
texts the player reads are not in the source: they are in `MUICHAOS.MSG`, which is not part of this
package.

## What you need

The module was built with Borland C++ 3.1 and the options of the Major BBS 6.x Developer's C Source
Kit (its `MAKDLL.CFG`, as a 6.x module carried it), linked with the Phar Lap 286|DOS-Extender SDK.
You need:

* **Borland C++ 3.1**: the compiler `BCC` 3.1, the linker `TLINK` 5.1 and the import library maker
  `IMPLIB` (its banner reads "Turbo ImpLib Version 1.0"), installed as `I:\BORLANDC`, with its math
  library `LIB\MATHH.LIB`. Use these versions. `SRC\BUILD.LNK` names `I:\BORLANDC\LIB\MATHH`: if
  Borland C++ 3.1 is installed elsewhere, change that line, and its `TURBOC.CFG`, to match.
* **Phar Lap 286|DOS-Extender SDK** (the `RUN286` directory). The build uses `BC3\LIB\C0PHDLL.OBJ`
  (the start-up object of a DLL), `BC3\LIB\FPDMY.OBJ` (the floating-point stub that follows it),
  `BC3\LIB\PHAPI.LIB`, `BC3\LIB\BCH286.LIB` (the library of C run-time routines that the Phar Lap
  SDK adds for Borland C++) and `INC\PHAPI.H`.
* **SDK headers and `XLTENV.EXE`** (the `WGSERV` directory): `GCOMM.H`, `MAJORBBS.H` and the
  headers they include, and `SRC\XLTENV.EXE`.

You also need a DOS environment: MS-DOS, a Windows 9x DOS window, or DOSBox-X.

### What the 6.x kit supplied, and how this package replaces it

The original build used files from the Major BBS 6.x Developer's C Source Kit. We did not have that
kit, so the package and the build kit make up for the following. If you have the 6.x kit, you may
use its own files instead; nothing here depends on the replacements except where noted.

| The 6.x kit's file | What this package uses instead | Why it is equivalent |
|---|---|---|
| `GCOMM.H`, `MAJORBBS.H` and the headers they include | The same headers of the Worldgroup 2 SDK (`WGSERV\SRC`) | All 525 functions compiled with them to the original's code exactly. One macro differs: the Worldgroup 2 `BTVSTF.H` defines `acqbtv` with another kernel routine than the 6.x header did. `HEADER.H` therefore redefines it after the SDK includes, for the Major BBS build only, as the 6.x header had it (a call of `obtbtv`), which is the call the original makes |
| `GALIMP.LIB`, `MSGIMP.LIB`, `GSBLIMP.LIB`, the import libraries of the BBS kernel | Made during the build by `IMPLIB` from `MAJORBBS.DEF`, `GALMSG.DEF` and `GALGSBL.DEF` | The Developer's Guide has the programmer make `GALIMP.LIB` from a DEF file in the same way. The DLL's imports (127 distinct functions, from `MAJORBBS`, `GALGSBL`, `PHAPI` and `DOSCALLS`) resolve in these DEF files, and the linked import table equals the original's |
| `BBSMSX`, the message compiler, and the message header it writes | `MUICHAOS.H`, the header of the module's own distribution | The message and option numbers the code uses are the ones the compiled module has. The Worldgroup 2 SDK's message compiler numbers every name the same and leaves out only the `LEVELn` lines, so the header is kept as shipped |
| `MAKDLL.CFG`, the compiler options file | `SRC\MAKDLL.CFG`, the options this module was built with | The same options the kit's file holds |

The floating-point start-up object `FPDMY.OBJ` and Borland's `MATHH.LIB` are the pieces the
Developer's Guide's link line for a 6.x module names after the start-up object and after `PHAPI`.
The module computes with `double` values in 11 of its 25 code segments (the compiler's emulator
calls), and uses the library's square root and its conversion of a floating-point value to a long
integer. The link takes twelve modules from `MATHH.LIB` (ten with code, two that hold only data)
into the DLL's first code segment, behind the start-up object, and two from `BCH286.LIB`: `labs`,
which the module calls in 33 places, and a data module that holds the stack length. All of these are
linked in, not part of the source.

**The Major BBS itself is not needed to build.** To *run* the module you need a Major BBS 6.x system
with the module's files from the distribution installed.

The build was tested in DOSBox-X. A ready-made build kit is also available,
`MUICHAOS-4.17-buildkit.zip`. It holds exactly the files the build needs (54 files), as a DOS drive
`C:` (Phar Lap and the SDK headers) and a drive `I:` (Borland C++ 3.1), with a DOSBox-X
configuration. Its `BUILDKIT.md` explains its use.

## Building

1. Copy the `SRC` directory to the DOS machine, to any directory.
2. If the SDKs are not in `C:\WGSERV` and `C:\RUN286`, set `MBBS` and `PHARLAP` to where they are,
   and make sure `BCC`, `TLINK` and `IMPLIB` are on the `PATH` (Borland C++ 3.1's `BIN` directory,
   with its `TURBOC.CFG`).
3. In that directory, run `BUILD.BAT`.

`BUILD.BAT` compiles the 28 C files with `MAKDLL.CFG`; the objects go to `OBJ\`. It makes the three
import libraries (`GALIMP.LIB`, `MSGIMP.LIB`, `GSBLIMP.LIB`, also in `OBJ\`) from the three DEF
files, then links with TLINK in the original's order (`BUILD.LNK`, whose `%PHARLAP%` the SDK's
`XLTENV` expands), using `MUICHAOS.DEF`. The result is `MUICHAOS.DLL` and its map file
`MUICHAOS.MAP`, next to the source. The build stops at the first error and prints `BUILD FAILED`.
It takes about 40 seconds in DOSBox-X. The last line of the build is `MUICHAOS.DLL built.`

The compiler prints no warning for any of the 28 files, and the linker prints none. The compiler's
warning switches in `MAKDLL.CFG` are on, so the source is clean under them.

## Checking the build

With this package and the toolchain above, the built DLL and the original compare as follows:

| | Original MUICHAOS.DLL | Built from this source |
|---|---|---|
| Size | 713,378 bytes | 713,378 bytes |
| SHA-256 | `3bd1bf4e337c74d1191ebc7c8e6d24309d83fe6a77e63b1808f1b6f939fd72b6` | `3bd1bf4e337c74d1191ebc7c8e6d24309d83fe6a77e63b1808f1b6f939fd72b6` |
| Bytes that differ | | 0 |

`BUILT/MUICHAOS.DLL` in this package is that build, so it can be compared without installing the
toolchain. Compare on the host, outside DOSBox-X, which has no file-compare command: on Linux,
`cmp`, given `BUILT/MUICHAOS.DLL` and the original, prints nothing when the two files are equal, and
`sha256sum BUILT/MUICHAOS.DLL` prints the hash in the table above. If your build gives a *different*
hash, check the compiler version first (see "Which compiler built it" in `RECOVERY.md`), then that
`MUICHAOS.DEF`, the three other DEF files and `MAKDLL.CFG` are unchanged, and that `LIB\MATHH.LIB`
is the one that comes with Borland C++ 3.1.

## Installing

The built DLL is the original: copy `MUICHAOS.DLL` into the BBS directory together with the module's
other files from the distribution (`MUICHAOS.MDF`, `MUICHAOS.MSG`, `MUICHAOS.MCV`, the data files
`ROOMFILE.DAT`, `ITEMFILE.DAT` and `CRITFILE.DAT`, the manual and the rest). The sysop registers the
copy with the game activation option of the module (`VALIDUS` in `MUICHAOS.MSG`; the codes come from
`Swords-of-Chaos-Activation-Codes.html`, see "Activation codes"); without a valid code the game runs
as a demonstration (see "Registration, activation and demonstration code" in
`RECOVERY.md`). We have compared the built file with the original byte by byte; we have not run it on
a live Major BBS.

## Working on the code

* **Style.** The source is the developer's own text (with a short description above almost every
  function), reformatted with clang-format using `.clang-format` (Google style, braces inserted,
  includes left in their order). Run `clang-format -i` on any file you change to keep it consistent.
  The functions carry no address comments: `FUNCTIONS.md` gives each function's address in the
  original.
* **Names.** Every name is the developer's: the 525 functions (the 140 that the DLL exports are
  listed in its export table in capitals; the source spells them as the developer did), the record
  fields, the variables and the parameters. No name is made of an offset or an address, and no
  parameter is called `arg1`. Nothing was renamed for this package.
* **Records.** Every record is reached by its field names; the 33 record layouts are in
  `HEADER.H`. The module's game files (under `MUICHAOS\DATA`: the rooms, items and monsters, the
  players and their names, the guilds, closets, offices and macros) are flat files that the code
  reads and writes whole records of; the only Btrieve record it keeps is the demonstration record
  (`RECOVERY.md`).
* **Build switches.** `HEADER.H` selects the build with preprocessor switches. The plain Major BBS
  build, which this DLL is, needs none. The source also holds the branches for the Annex
  (`SOC2`) and for the Worldgroup DOS and NT builds (`GCDOS`, `GCWINNT`); they compile to nothing
  in this build and were not built or tested here.
* **Data layout.** Borland C++ 3.1 puts initialised variables first (in source order), then the
  uninitialised ones in *reverse* source order, then the string literals in order of first use. The
  module's variables stand in `MAJOR.C` (its data segment is 23,924 bytes) in the developer's order;
  the other files hold only string literals, except `UTIL.C` and `QUEST.C`, which have one variable
  each. Do not reorder variables if you want to keep
  the original's data layout.
* **Order of functions.** Borland C++ compiles a call to a function defined earlier in the same file
  as a near call, and a call to a later function as a far call that the linker shortens. The
  functions are in the order of the original's code and the later ones have prototypes; moving a
  function changes the code.
* **Exports.** Every exported function carries the SDK's `EXPORT` keyword; the order of the
  declarations and of the functions gives the export table the original's order. `MUICHAOS.DEF`
  names only the start-up object's export. Adding `EXPORT` to another function adds an export.
* **Imports.** The order of the names in the three DEF files fixes the module's import table. Keep
  them, and keep the library order in `BUILD.LNK`.
* **Compiler options.** `MAKDLL.CFG` applies to every function. No `#pragma option` line is needed.
* **After a change** the DLL no longer matches the original. That is expected, and any version of the
  module built this way is a valid DLL. Keep the compiler release: a different one changes the code
  even for the unchanged source.
* **Message files.** If you change the layout of `MUICHAOS.MSG` (add, remove or reorder options or
  messages), regenerate `MUICHAOS.H` with a message compiler and copy it into `SRC`. The package and
  kit do not include a message compiler.
* **Adding a source file.** Add a compile line to `BUILD.BAT` and the object's name to
  `BUILD.LNK`.

## Where to read next

* `FILES.md`: what each file does, in link order.
* `FUNCTIONS.md`: each function and its address in the original.
* `RECOVERY.md`: the checks and the results for every file, how the registration, activation and
  demonstration code is organised, which compiler built the original and how the code shows it, and
  the original program's oddities that the source keeps as they are.
