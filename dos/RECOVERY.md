# Swords of Chaos 4.17 (MUICHAOS.DLL): recovery report

## Result

| | |
|---|---|
| Original | `MUICHAOS.DLL`, Swords of Chaos for The Major BBS 6.x (the module's own text reads "Version 4.17"): 713,378 bytes, 60 segments (26 code segments, 32 data segments, the default data segment and the stack), 141 exports (the start-up object's `BCC286_EXE` and the module's 140 functions), 127 imported functions from four modules, 26,999 relocations |
| Source | 28 C files (one for each object of the original), 5 shared headers, 1 message header, a definition file for the DLL, three for the kernel imports, and the compiler options file; the module developer's own text |
| Functions | 525 in 28 files, 437,797 bytes of code. **All 525 compile to exactly the original's code.** |
| Data | **Identical**: every variable, initial value and string literal, in the original's order, in the 26 data segments of the objects (29,127 bytes) |
| Linked DLL | **Byte-identical.** 713,378 bytes, SHA-256 `3bd1bf4e337c74d1191ebc7c8e6d24309d83fe6a77e63b1808f1b6f939fd72b6`, built with Borland C++ 3.1 |

The source in this package builds the original file. The compiler release matters, and the original's
own code shows which one it was (see "Which compiler built it"). Everything not known about the
original is listed under "Limits and open questions".

## How the source was checked

1. **The source.** The module developer's own source tree for this release was available: 28 C files,
   five headers, the compiler options file and a link list. It was used as it stands, with the
   developer's names and layout. Before anything else was done with it, the whole tree was compiled
   with each compiler that could be a candidate and every object compared with its place in the
   original DLL (step 3). Borland C++ 3.1 with the options file gave the original's code for 27 of
   the 28 files as the developer wrote them.
2. **The three places where the developer's text differs from the release.** In `MAJOR.C` three
   places gave other code than the original's, and each was found from the difference in the size of
   the function and then in its instructions:
   * `init__muichaos` (original address 2:0000) announces the module's name and version in a
     different way: the developer's text formats the string and passes it to the module's own
     `NOTIFY` routine; the original calls the kernel's status-line routine `shocst` directly, with a
     format and the game's by-line. The by-line is one string literal, kept byte for byte, and the
     data segment grows by exactly its length.
   * `Check_Validus` (2:8371) reads the demonstration record from the kernel's generic data file with
     a four-argument call of `obtbtv`. The developer's text writes `acqbtv`, a macro of the SDK's
     header `BTVSTF.H`. In the 6.x header the macro expands to that call; in the Worldgroup 2 header
     (the only one available) it expands to a call of another routine, `obtbtvl`. `HEADER.H`
     therefore redefines `acqbtv` after the SDK includes for the Major BBS build, as the 6.x header
     had it. Writing the `obtbtv` call out in `MAJOR.C` gives the same bytes; the macro form keeps the
     developer's line.
   * `Check_Validus` also sets the number of players for each of the six activation levels. The
     developer's text sets the same value for all six; the original sets a lower value for each of the
     five lower levels. The five values in the source are the original's, each marked `4.17 release
     value`.
3. **Compiler.** The original was built with Borland C++ 3.1 (BCC 3.1) and the options file of the
   6.x SDK for module DLLs (`MAKDLL.CFG`: the Worldgroup 2 SDK's switches plus `-O` and the five
   global optimiser switches `-Ob -Oe -Os -Ol -Op`, with `-k-` and `-K`). The developer's own options
   file is the same as this one except for the path it writes its objects to. The proof is the whole
   tree compiled with each candidate (see "Which compiler built it"): Borland C++ 3.1 reproduced all
   28 objects and all 525 functions; Borland C++ 3.0 7 objects and 136 functions; Borland C++ 4.52 no
   function; Turbo C++ 3.0 does not accept the options file.
4. **Object boundaries and link order.** The DLL's segments and their relocation records show how it
   was put together. Code segment 1 (3,183 bytes) holds no code of the module: it is the Phar Lap
   start-up object (`C0PHDLL`, 424 bytes) followed by library modules (see "Results per file"). The
   module's own code is in code segments 2 to 26 (437,797 bytes). Every function loads its data
   segment within a few bytes of its start, so the load identifies the object: a data segment is one
   object's, and the code range that loads it is that object's functions. 23 of the 28 objects fill a
   code segment of their own; `BANK.C` and `HELP.C` share segment 4, and `GCOMBAT.C`, `MACROS.C` and
   `DEATH.C` share segment 17, because the linker joins small objects into one segment; inside such a
   segment the boundary is where the data-segment load changes. `CONTEXT.C` and `DEATH.C` have no
   data of their own: their code loads the data segment of the object that follows them (`SERVER.C`
   and `MOVING.C`). The order of the 28 files is in `BUILD.LNK`.
5. **Data layout.** Borland C++ 3.1 lays the data out as follows: initialised file-scope variables
   and function statics first, in source order; then the variables without initialiser in *reverse*
   order of their first appearance (an `extern` counts as an appearance); then the string literals in
   order of first use, with duplicates and tails merged by `-d`. Nothing is aligned. The module's
   variables stand in the first object, `MAJOR` (data segment 27, 23,924 bytes); `UTIL.C` and
   `QUEST.C` hold one variable each; the other objects have only string literals. The module has no
   `static` function or variable.
6. **Call forms.** Borland C++ compiles a call to a function defined earlier in the same file as
   `push cs; call near`, and a call to a function defined later as a far call that the linker turns
   into `nop; push cs; call near` when the callee ends up in the same segment. The functions are in
   the order of the original's addresses and later ones have prototypes.
7. **Per-object comparison.** Each of the 28 files was compiled with that toolchain and compared with
   its place in the original DLL: the code of every function, every relocation target, the data image
   and the order of the string literals. All 28 are identical. The largest function, the input state
   machine `chaos_input` (16,427 bytes), is one function; 11 functions are longer than 4,096 bytes.
8. **Exports.** The DLL exports 141 names: `BCC286_EXE`, the start-up object's, and the 140 functions
   of the module, each declared with the SDK's `EXPORT` keyword. Borland C++ writes the export
   records of the functions in the reverse of the order of their first declaration, and the linker
   numbers the exports in that order, so the order in which the headers and the files declare them is
   the original's export order. `MUICHAOS.DEF` names only `BCC286_EXE`.
9. **Imports from the BBS.** The DLL imports four modules (`DOSCALLS` and `PHAPI`, used by the
   start-up object only, and `MAJORBBS` and `GALGSBL` for the BBS kernel: 114 and 11 functions) and
   calls kernel functions by ordinal. The linker copies an import library's module name as it finds
   it, so the three libraries are made at build time by Borland C++ 3.1's own `IMPLIB`, from DEF files
   that list the kernel's exports with their ordinals, as the Developer's Guide has the programmer
   make `GALIMP.LIB`. The link line names the `GALMSG` library as the Developer's Guide does; the
   module imports nothing from it.
10. **Linking.** The start-up object, `FPDMY` and the 28 objects are linked with TLINK 5.1
    (`/Twd /s /n`) and the libraries `PHAPI`, `MATHH`, `GALIMP`, `MSGIMP`, `GSBLIMP` and `BCH286`;
    `MUICHAOS.DEF` gives the description (the DLL's file name) and the start-up object's export.
11. **Whole-DLL comparison.** The DLL built from the source was compared with the original: header,
    all tables, every segment, the relocation sets and their order, and finally the whole file (equal,
    hash above). The same comparison was run on a DLL built from the package's own `BUILD.BAT` by the
    build kit, in an empty folder.
12. **Names and readability.** See "Names and meanings" below.

## Results per file

All 28 files were compared whole, code and data, with the original. "Code" is the original's code
segment and the range of it that the file's functions fill; "Exported" counts the functions that are
exports of the DLL; the rest are public functions that other files call.

| File | Code (segment:range) | Code bytes | Functions | Exported | Data segment | Lines | Result |
|---|---|---|---|---|---|---|---|
| MAJOR.C | 2:0000-9AA8 | 39,592 | 27 | 10 | 27 (23,924 bytes) | 5,593 | code and data identical |
| MERC.C | 3:0000-26CF | 9,935 | 10 | 10 | 28 (194 bytes) | 1,090 | code and data identical |
| BANK.C | 4:0000-10E2 | 4,322 | 6 | 6 | 29 (15 bytes) | 326 | code and data identical |
| HELP.C | 4:10E2-1BCA | 2,792 | 6 | 0 | 30 (179 bytes) | 435 | code and data identical |
| MAIL.C | 5:0000-22AF | 8,879 | 12 | 12 | 31 (201 bytes) | 935 | code and data identical |
| OFFICES.C | 6:0000-2E51 | 11,857 | 16 | 3 | 32 (156 bytes) | 1,379 | code and data identical |
| UTIL.C | 7:0000-13C3 | 5,059 | 6 | 2 | 33 (1,014 bytes) | 696 | code and data identical |
| FILEIO.C | 8:0000-66C1 | 26,305 | 49 | 3 | 34 (1,130 bytes) | 3,312 | code and data identical |
| BAGS.C | 9:0000-2164 | 8,548 | 14 | 14 | 35 (102 bytes) | 964 | code and data identical |
| CONTEXT.C | 10:0000-01B8 | 440 | 6 | 2 | none | 68 | code and data identical |
| SERVER.C | 11:0000-B99B | 47,515 | 63 | 2 | 36 (17 bytes) | 5,680 | code and data identical |
| FAME.C | 12:0000-14C7 | 5,319 | 7 | 3 | 37 (29 bytes) | 560 | code and data identical |
| TALK.C | 13:0000-0D3B | 3,387 | 7 | 2 | 38 (11 bytes) | 421 | code and data identical |
| QUEST.C | 14:0000-7EDD | 32,477 | 11 | 3 | 39 (14 bytes) | 2,589 | code and data identical |
| SUBS.C | 15:0000-7117 | 28,951 | 60 | 4 | 40 (151 bytes) | 3,688 | code and data identical |
| MCOMBAT.C | 16:0000-1B8D | 7,053 | 6 | 3 | 41 (33 bytes) | 742 | code and data identical |
| GCOMBAT.C | 17:0000-10C0 | 4,288 | 4 | 3 | 42 (10 bytes) | 385 | code and data identical |
| MACROS.C | 17:10C0-1808 | 1,864 | 6 | 2 | 43 (35 bytes) | 248 | code and data identical |
| DEATH.C | 17:1808-1FB3 | 1,963 | 2 | 2 | none | 196 | code and data identical |
| MOVING.C | 18:0000-56AA | 22,186 | 25 | 3 | 44 (15 bytes) | 2,221 | code and data identical |
| IPC.C | 19:0000-1351 | 4,945 | 5 | 5 | 45 (20 bytes) | 428 | code and data identical |
| COMMAND.C | 20:0000-463D | 17,981 | 20 | 2 | 46 (104 bytes) | 2,401 | code and data identical |
| EDIT.C | 21:0000-5F7F | 24,447 | 15 | 2 | 47 (795 bytes) | 3,056 | code and data identical |
| COMBAT.C | 22:0000-4B0E | 19,214 | 14 | 4 | 48 (102 bytes) | 2,127 | code and data identical |
| MAGIC.C | 23:0000-9BE3 | 39,907 | 31 | 2 | 49 (149 bytes) | 4,610 | code and data identical |
| DISPLAY.C | 24:0000-47F9 | 18,425 | 37 | 2 | 50 (221 bytes) | 2,520 | code and data identical |
| ITEMS.C | 25:0000-57A2 | 22,434 | 32 | 32 | 51 (63 bytes) | 2,622 | code and data identical |
| GUILDS.C | 26:0000-4530 | 17,712 | 28 | 2 | 52 (443 bytes) | 1,903 | code and data identical |
| **Total** | | 437,797 | 525 | 140 | 29,127 bytes | 51,195 | |

Of the 525 functions, 140 are exports and 385 are public functions that other files call; none is
`static`. `FUNCTIONS.md` gives each function's address.

The remaining parts of the DLL come from the toolchain and are linked in, not part of the source:
code segment 1 (3,183 bytes: the Phar Lap start-up object, 424 bytes; ten `MATHH.LIB` modules with
code and the two data-only modules `HUGEVAL` and `MATHWHY`; and the `BCH286.LIB` module `LABS` with
`_labs`, 47 bytes, with the data-only `STKLEN`), the library data segments 53 to 58 (285 bytes), the
default data segment (segment 59, 162 bytes, which also holds the 2-byte data of `FPDMY` and the
stack length that the start-up object asks for) and the stack (segment 60, 128 bytes). They are
byte-identical to the original's.

`CONTEXT.C` has no data of its own and its code loads the data segment of `SERVER.C` (segment 36);
`DEATH.C` has none either and loads that of `MOVING.C` (segment 44), the object after it. Both are
the files' real behaviour, not a missing piece: they hold no variable and no string literal.

The compiler prints no warning with `BUILD.BAT`, with the warning switches of `MAKDLL.CFG` on. The
linker prints none.

## What the module does

Swords of Chaos is a multi-player fantasy adventure game. Players make a character of a class and a
race, explore the rooms of the realm, fight monsters and each other, cast spells, collect and trade
items, keep them in bags and closets, bank gold, and join guilds that hold turf and a treasury. The
game has quests and trainers, a hall of fame, offices that players vote for, mail and message
boards, command macros and the game operator's editors for rooms, items, monsters and characters.
What each source file does is in `FILES.md`.

The module keeps its own flat files under `MUICHAOS\DATA` (players and their names, rooms, items,
monsters, guilds, closets, offices, macros, the news and the reports) and reads and writes whole
records with `fread` and `fwrite`; the only Btrieve access is the demonstration record (below). The
record sizes in `HEADER.H` are the ones the code reads and writes, and they equal the sizes in the
module's shipped data files (an item 111 bytes, a monster 188, a room 701, in the files with 955, 968
and 1,592 records).

## Registration, activation and demonstration code

The registration, activation and demonstration code is part of the source and is as the original has
it: no check is bypassed or altered. It is described here by purpose, inputs, location and effect; the
steps themselves are in the readable C. The checks are proved by the byte-identical rebuild: every
function of this code compiles to the original's bytes. The package's activation page,
`Swords-of-Chaos-Activation-Codes.html`, makes the codes with the same steps (README.md, "Activation
codes"). The codes it makes were accepted, each with its own number of players, and other codes
(among them the same codes with one letter changed) refused, by this routine and the start-up and
sign-on lines that use its result, compiled from this source with Borland C++ 3.1 into a small test
program: 888 codes accepted, 8,880 refused. No code was entered on a BBS; the module was not run.

| Check | Purpose | Inputs | Where | Effect |
|---|---|---|---|---|
| Activation code | Sets how many players the game allows | The activation code text (option `VALIDUS` of `MUICHAOS.MSG`), the BBS's registration number (`bturno`) and the sysop's own limit (option `MAXUSER`) | `MAJOR.C`: `Check_Validus`, called from `init__muichaos` at start-up and again from `Chaos_Server` (`SERVER.C`) each time the server reopens the game's data files | The code is accepted when it is one of the codes that belong to this registration number; each level stands for its own number of players, which the check stores in `globals->validus_users`. The codes differ between the plain Major BBS build, the Worldgroup builds and the Annex, which the build switches select. The player slots the game allocates (`NTERMS`) follow from the limit: the sysop's `MAXUSER` plus one, at most the number of channels and at most the level's limit |
| Refused registrations | Refuses certain registrations whatever the code | The registration number and the activation code text | `MAJOR.C`: `Check_Validus` | A short list of registration numbers, kept in a disguised form, is refused whatever the code, and so is an empty activation option: the copy is treated as deactivated at once |
| Demonstration mode | Lets a copy without a valid code run for a trial period | The same inputs: a code that matches no level | `MAJOR.C`: `Check_Validus` | The game runs with the sysop's `MAXUSER` as the player limit and the demonstration flag (`globals->demo`) is set |
| Demonstration period | Limits a demonstration copy in time | Today's date and a record of the kernel's generic data file | `MAJOR.C`: `Check_Validus` | The record, keyed by the module's name and a fixed user ID, holds the date of the first start; it is written on the first start ("Demo Activated"). Within the period the start-up lines say how many days are left; when the period is over, the clock was set back, or the copy was refused, status lines at start-up report "Deactivated!" with the party to call for registration, and the player limit is set to zero |
| Closed game | Keeps players out of a copy that is deactivated | The player limit | `IPC.C`: `Sign_Me_On` | While the limit is zero, a player who tries to sign in is refused entry with message 1354 (`MSG1354`). The start-up routine shows the limit and the player slots it allocated (`MAJOR.C`, `init__muichaos`) |

The number the check sets, `validus_users`, is written only in `Check_Validus` and read at the places
above; the readers are ordinary game code.

Two oddities of this code are kept as they are. The comments beside the five lower levels name user
counts one lower than the values the code sets, because the code counts one extra slot (the start-up
line subtracts it again). And the status lines of a deactivated copy, with the contact details they
carry, are program data and are kept byte for byte.

The developer's four small programs that make activation codes (`ACTKEY.C`, `SOCKEY.C`, `WGKEY.C`
and `SOCKEY3.C`) are in the package unchanged, because they belong to the developer's tree. They are
not part of the DLL, and they were not compiled or run.

## Which compiler built it

The whole module was compiled with each candidate compiler and the options file, and every object
compared with its place in the original.

| Compiler | Result for the whole module |
|---|---|
| Borland C++ 3.1 | 28 of 28 objects identical, 525 of 525 functions, every data segment identical; the whole DLL identical |
| Borland C++ 3.0 | 7 of 28 objects identical (`BANK`, `HELP`, `UTIL`, `CONTEXT`, `FAME`, `MACROS`, `EDIT`), 136 of 525 functions; every data segment still equal |
| Borland C++ 4.52 | none of the 525 functions identical |
| Turbo C++ 3.0 | cannot compile with the options file (it has no global optimiser: "Incorrect command line option: -Ob") |

Four things in the original show the release as well:

* **The signed division by 2.** The code halves a signed number in 36 places as `cwd`; `sub ax,dx`;
  `sar ax,1`, which is Borland C++ 3.1's form; no quotient is written with `idiv` as Borland C++ 3.0
  does.
* **The math library.** The link includes `MATHH.LIB`. Its conversion module `XCVT`, in code segment
  1 at offset 07DE, is 0x213 (531) bytes long, which is the size of the Borland C++ 3.1 library's
  module.
* **The linker.** The executable header's linker version bytes are `05 0A`: TLINK 5.1, the linker of
  Borland C++ 3.1.
* **Far pointers indexed by a register.** The original has 9 sites that add the index first (the form
  Borland C++ 3.1 writes) and 1 based-indexed site.

These are signs and not proof: the proof is the whole-module comparison above. Nothing in
the DLL was made by an assembler: every function is C.

## Compiler options and versions

* **Options.** All files are compiled with `MAKDLL.CFG` as it is. No `#pragma option` line is needed:
  every function compiles with the file's switches.
* **Compiler versions.** Only Borland C++ 3.1 reproduced every function and the whole DLL.
* **Linker.** TLINK 5.1 (Borland C++ 3.1) with `/Twd /s /n`.
* **Source forms that the bytes require.** None beyond the three places described above: the
  developer's text compiles as it stands.

## Names and meanings

The names are the developer's own, in the developer's spelling; nothing was renamed for this package.

* **Functions.** All 525 functions have the developer's names, including the 140 the DLL exports
  (the DLL's export table keeps them in capitals; the source spells them as the developer did). No
  function has a name made from its address. The original address of every function is in
  `FUNCTIONS.md` (code segment and offset: `2:8371` is offset 8371 of code segment 2), not in the
  source.
* **Record fields.** The 33 record layouts of `HEADER.H` use the developer's field names. None of the
  687 distinct member names (each name counted once per record layout) is made from an offset.
* **Variables.** The 90 variables of the module are named by the developer; none is named for its
  address.
* **Parameters and locals.** Every parameter is named (none is called `arg1`). Local variables are
  the developer's.

## Original program defects and oddities kept as they are

The source is the developer's text, defects included, so that the bytes are the original's.

* The module copies text with unbounded calls throughout: 224 `strcpy`, 31 `strcat` and 487
  `sprintf` calls, and 22 `strncpy` calls. These are the call sites in the 28 C files, outside
  comments, string literals and character literals, counted in every branch of the source (the
  Annex and Worldgroup branches included); `HEADER.H` has three more `strncpy` calls in the bodies
  of its macros `NOW`, `TODAY` and `CONV_DATE`. The SDK's own examples do the same. Replacing them
  with bounded calls changes the DLL's bytes.
* The comments beside the five lower activation levels name user counts that are one lower than the
  values the code sets (see "Registration, activation and demonstration code").
* The source keeps branches for builds other than this DLL: the Annex (`SOC2`) and the Worldgroup DOS
  and NT builds (`GCDOS`, `GCWINNT`). They compile to nothing in this build.

## Limits and open questions

* **Names.** All names are the developer's. Nothing was renamed.
* **Three places differ from the developer's text** (see "How the source was checked"). The reason
  they differ (the tree being a little older than the release) is not known.
* **Not run.** The module was compared with the original byte by byte but was not run on a Major BBS,
  and no activation code was entered on one; the codes of the activation page were tried only in the
  test program described under "Registration, activation and demonstration code".
* **The developer's other files** (their build files, four activation-code programs and the offline
  editor's source) are in the package unchanged; they were not built or run, and no claim is made
  about them. The Annex and the Worldgroup DOS and NT branches of the source are likewise unproven.
* **Not in this package.** The message file `MUICHAOS.MSG`, the manual and the data files of the
  distribution, and the message compiler.
