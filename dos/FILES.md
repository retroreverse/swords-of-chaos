# Source files

One entry per file. The 28 C files come first, in the order the original DLL links them (the order
of its code segments); then the headers, the build files and the files of the developer's own that the
build does not use. `FUNCTIONS.md` lists every function with its address in the original DLL.

The C files and the five headers `HEADER.H`, `GLOBALS.H`, `PROTO.H`, `SPELLS.H` and `STATS.H` are
the module developer's own text. The files carry no description at their top, so the entries below
are written from what the code does.

## MAJOR.C

The main file (27 functions, 10 exported) and the one that defines the module's global variables.
It holds the start-up routine `init__muichaos` (reads the options, allocates the player slots and
tables, registers the module with the BBS and announces the game), the module's entry points that
the BBS calls (`chaos_login`, `chaos_input`, `chaos_status`, `chaos_hup`, `chaos_clean`,
`chaos_delete`, `chaos_shutdown`), the input state machine `chaos_input`, the main menu, the
creation of a new character, the new-day processing, the choice of class and race, the commands
`Suicide`, `Switch`, `Outlaw` and `Change_Name_Title`, and the registration, activation and
demonstration check `Check_Validus` (see `RECOVERY.md`). The check is called from `init__muichaos`
and, again later, from the server routine in `SERVER.C`.

## MERC.C

The mercantile and the guild stores: selling and buying items, the catalogues of what is for sale
and the reading and writing of the catalogue files. 10 functions, all exported.

## BANK.C

The bank: deposits, withdrawals and transfers of gold, for a player and for a guild's treasury.
6 functions, all exported.

## HELP.C

The help commands: the help text, the list of commands and the help for spells and classes.
6 functions. Packed behind `BANK.C` in the same code segment of the original.

## MAIL.C

Mail and the message boards: the mail menu, posting and reading public and guild forum messages,
the checks for new mail, erasing mail and the censor for what players write. 12 functions, all
exported.

## OFFICES.C

The offices of the realm and the voting for them: the office menu, impeachment, abdication and
resignation, casting and erasing votes, the list of offices and the law-enforcement commands
(arrest, parole, pardon, fines). 16 functions.

## UTIL.C

The game operator's reports on monsters, items and rooms, which the game writes to files. 6 functions.

## FILEIO.C

The game's files: opening, closing, reading and writing the player, room, item, monster, closet and
coward files, the creation of a new character record, the lists of the most powerful and the evil players, the
obituaries, the daily announcement and the day file. 49 functions. The files are flat files read with
`fread` and written with `fwrite`.

## BAGS.C

Containers: bags and the things in them (putting in, taking out, tossing, weighing, valuing,
listing and destroying). 14 functions, all exported.

## CONTEXT.C

Short helpers that find a character, monster or port by number, name or position, and step to the
next or previous user. 6 functions. The file has no data of its own; its code uses the data
segment of `SERVER.C`.

## SERVER.C

The game's periodic server routine `Chaos_Server` and the world it drives: timers, invasions,
roaming monsters and their attacks and spells, healing and the regeneration of magic, traps,
poison and drained strength, the messages the server sends and the regular re-check of the
activation. 63 functions.

## FAME.C

The hall of fame: recording and reading fame and the player's current fame. 7 functions.

## TALK.C

What monsters say, and the oracle and the huntress quest. 7 functions.

## QUEST.C

Training, quests, experience and levels: awarding experience for kills, the quest list and the
selection of a quest, and the trainer's charges. 11 functions.

## SUBS.C

Shared helper routines used all over the game: names of monsters and players, level and bonus
calculations, armour class, statistics and prompts, the timers list, searching for a character or
monster, the pseudo-random number generators `RANDOM` and `LRAND`, and the setting of values.
60 functions.

## MCOMBAT.C

Combat in which a monster is the target: attacks on monsters, bashing, wounds, kills and dragging
a monster. 6 functions.

## GCOMBAT.C

Combat in which a player is the target: attacks on players, bashing, kills and dragging a player.
4 functions. Packed in one code segment with `MACROS.C` and `DEATH.C`.

## MACROS.C

The players' command macros: setting, listing, erasing, reading and writing them. 6 functions.

## DEATH.C

What happens when a player is killed and the long sleep that follows. 2 functions. The file has no
data of its own; its code uses the data segment of `MOVING.C`.

## MOVING.C

Movement: moving a player between rooms, pursuit and following, fleeing, traps, special exits,
captives, closets and the checks that decide whether a move is allowed. 25 functions.

## IPC.C

Messages between players and signing in and out of the game: `Send_Buf`, `Message`, `send`,
`Sign_Me_On` and `sign_me_off`. 5 functions, all exported. `Sign_Me_On` is where a copy whose
demonstration has ended is turned away.

## COMMAND.C

The command interpreter `do_command` and the plain commands: inventory swapping, searching, hiding,
ignoring, talking, tracking, quitting, the settings of options and the arena bets. 20 functions.

## EDIT.C

The game operator's editors: the game operator's menu, permits, stores, offices, characters,
permanent monsters, items, monsters and rooms, with the full-screen editing that goes with them.
15 functions.

## COMBAT.C

The rules of combat: performing an attack, rolling the dice, damage, armour class, weapon bonuses,
instilled weapons and the checks for a fumble. 14 functions.

## MAGIC.C

Spells and the effects of magic: casting, chanting, instilling, curses, healing, sleep, shockwave,
dispelling, summoning, teleporting, visions, invisibility, rings and the end of an affect.
31 functions.

## DISPLAY.C

What the player sees: rooms, items, monsters and other players, inventory and burden, health, the
lists of spells, the time and the attacks. 37 functions.

## ITEMS.C

Items: picking up, dropping, tossing, giving, stealing and robbing, wearing, wielding and holding,
using items and magic devices, weights and values, labels and the assembly of puzzles.
32 functions, all exported.

## GUILDS.C

Guilds: the guild menu, joining, resigning, black-balling, the guild master and the members, the
treasury and its dues and turf fees, turf and its checks, and the guild files. 28 functions.

## HEADER.H

The shared header: the build switches (the plain Major BBS build is the default; the Worldgroup DOS
and NT builds and the Annex are further switches), the include of the SDK headers, the constants and
macros of the game, and the 33 record layouts (characters, items, monsters, rooms, guilds, offices,
the globals record and others). In this package it also redefines `acqbtv` for the Major BBS 6.x
build (see `README.md`).

## GLOBALS.H

The declarations of the game's global variables, defined in `MAJOR.C`.

## PROTO.H

The prototypes of the functions that are called from another file.

## SPELLS.H

The table of spells (index, name, level, magic-point cost), included by `MAJOR.C`.

## STATS.H

The table of the statistic levels (random factor and base for each level), included by `MAJOR.C`.

## MUICHAOS.H

Message and option numbers for `MUICHAOS.MSG`, as the module's own distribution has them (1,831
names). Regenerate it only when the layout of `MUICHAOS.MSG` changes (`README.md`).

## MUICHAOS.DEF

Module definition: the DLL name (`MUICHAOS`), `PROTMODE`, the description (the DLL's file name) and
the start-up object's one export. The module's other 140 exports come from the functions that carry
the SDK's `EXPORT` keyword. Keep the file as it is.

## MAKDLL.CFG

The compiler options the module was built with (Borland C++ 3.1): `-2 -P-c -d -mh! -h -Tt -K -c`,
the defines `-DTSC_C -DPHARLAP`, the optimiser switches `-O -Ob -Oe -Os -Ol -Op` (`-O` is given
twice), `-k-`, the warning switches (`-w...`) and `-g255`. `BUILD.BAT` passes it to `BCC` as a
response file. Do not change the optimiser or code-generation switches if you want to keep the
original's code.

## MAJORBBS.DEF, GALMSG.DEF, GALGSBL.DEF

The functions the module may call in the BBS kernel (`MAJORBBS`, 994 exports) and its two companion
libraries (`GALMSG`, 64 exports, and `GALGSBL`, 100 exports), each with its ordinal. `BUILD.BAT`
turns each file into an import library (`GALIMP.LIB`, `MSGIMP.LIB`, `GSBLIMP.LIB`) with Borland's
`IMPLIB`; the linker takes the module's import table from them. They are not part of the finished
DLL, and the BBS itself is not needed to build.

## BUILD.BAT, BUILD.LNK

The build: `BUILD.BAT` compiles the 28 C files with `MAKDLL.CFG`, makes the three import libraries
and links; `BUILD.LNK` lists the start-up object `C0PHDLL`, the floating-point stub `FPDMY`, the 28
objects in the order of the original's code segments, the map file, and the libraries `PHAPI`,
`MATHH`, `GALIMP`, `MSGIMP`, `GSBLIMP` and `BCH286`. The SDK's `XLTENV` expands the `%PHARLAP%` in
it. See `README.md`.

## The developer's own files that the build does not use

These files are copies of the module developer's own, byte for byte, and are not part of the proof:
`BUILD.BAT` does not use them, they were not built or run for this package, and nothing about them
is claimed.

### SRC\MAKEFILE, SRC\CHAOS.LNK, SRC\SOC.LNK, SRC\README.TXT

The developer's own build files for `MUICHAOS.DLL` and for the Annex, and a three-line note on how
the two are selected. They name the developer's own directories and an older linker and library set
than the one this package builds with.

### SRC\ACTKEY.C, SRC\SOCKEY.C, SRC\WGKEY.C, SRC\SOCKEY3.C

The developer's four small programs that make activation codes for the game and for the Annex, each
for one of the two BBS families. They are not part of the DLL, and they were not compiled or run for
this package.

### UTIL\EDITOR.C and the files beside it

The source of the developer's offline editor for rooms, items and monsters (`SOCEDIT.EXE`, a
separate DOS program, not part of the DLL), with its `MAKEFILE`, `CL.CFG`, `LNK.BAT`, `ZIPEDIT.BAT`,
its `README.TXT` and the seven screen files `MUICHAOS.ED1` to `MUICHAOS.ED7`. The editor was not
built for this package.
