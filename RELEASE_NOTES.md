# Release Notes — Swords of Chaos v3.0-fixed (DOS + NT)

## What's Fixed / New in This Release

- **Forced-Flee Infinite Loop Hang (`S5`):** Bounded the `do { ... } while (me.location == 0)` exit-selection loop in `src/MOVING.C` (`Flee()`) to 64 attempts with safe fallback to `orig_loc`, preventing a full BBS host hang when a player is feared/fleeing in a room with no usable visible exits.

## DOS vs NT Behavioral & Compatibility Choices

- Kept per-edition realm data (`CRITFILE[471]` Lv 75 Grimskull on DOS vs Lv 285 Lestat on NT; both realms keep Lv 75 Grimskull for the Axe of Doomgiver quest) and unified DOS+NT `src/` with `#ifdef GCWINNT`.

## Sysop Installation

1. Back up your existing module `.DLL`, `.MSG`/`.MCV`, and `.DAT` files.
2. Unzip the matching release package (`*-dos.zip` for MajorBBS 6.2 / Worldgroup 2 DOS, or `*-nt.zip` for Worldgroup 3.x NT) into your BBS server directory.
3. Run `CNF` / Worldgroup Configuration to verify module options and restart the BBS.
4. To reproduce the original unmodified shipping binary, check out the frozen `byte-exact` tag/branch in this Git repository.
- **256-Line Concurrency (`HEADER.H`):** Raised `MAX_CHANNELS` from `101` to `257` (256 ordinary player slots + 1 monitor slot) so `MAXUSER=256` is no longer clamped to 100 players.
