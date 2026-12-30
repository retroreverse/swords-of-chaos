"""Write the build inputs for MUICHAOS.DLL: BUILD.LNK, INC.CFG and RUN.BAT.

The C is compiled straight from ../../SRC (mounted as M:); no source is copied or changed.
Compiler options come from the original SRC/MAKDLL.CFG; object order from SRC/BUILD.LNK.
"""
from hashlib import sha256
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEDOS = Path.home().joinpath('agent/dedos')
# the distribution's DLL, not this repository's BUILT/ copy (which is itself a build result)
DLL = DEDOS / 'research/nextgen-bbs/linux-live/byo-all/soc/MUICHAOS.DLL'
SHA = '3bd1bf4e337c74d1191ebc7c8e6d24309d83fe6a77e63b1808f1b6f939fd72b6'
# the original link order: one object per code/data segment pair
OBJECTS = ('MAJOR MERC BANK HELP MAIL OFFICES UTIL FILEIO BAGS CONTEXT SERVER FAME TALK QUEST SUBS '
           'MCOMBAT GCOMBAT MACROS DEATH MOVING IPC COMMAND EDIT COMBAT MAGIC DISPLAY ITEMS GUILDS').split()
IMPLIBS = [('GALIMP', 'MAJORBBS'), ('MSGIMP', 'GALMSG'), ('GSBLIMP', 'GALGSBL')]


def put(name, lines):
    (HERE / name).write_bytes(('\r\n'.join(lines) + '\r\n').encode('ascii'))


def main():
    got = sha256(DLL.read_bytes()).hexdigest()
    assert got == SHA, f'reference DLL is {got}'
    put('INC.CFG', ['-Im:\\;p:\\inc;s:\\;b:\\include', '-Lb:\\lib'])
    put('BUILD.LNK', ['p:\\bc3\\lib\\c0phdll p:\\bc3\\lib\\fpdmy +'] + [o + ' +' for o in OBJECTS[:-1]] + [
        OBJECTS[-1], 'MUICHAOS.DLL', 'MUICHAOS.MAP /m',
        'p:\\bc3\\lib\\phapi b:\\lib\\mathh ' + ' '.join(l for l, _ in IMPLIBS) + ' p:\\bc3\\lib\\bch286 /Twd /s /n',
        'm:\\muichaos.def'])
    bat = ['@echo off', 'path b:\\bin']
    for o in OBJECTS:
        bat.append(f'b:\\bin\\bcc @m:\\MAKDLL.CFG @INC.CFG m:\\{o}.C > {o}.LOG')
    for i, (lib, d) in enumerate(IMPLIBS):
        bat.append(f'b:\\bin\\implib {lib}.LIB m:\\{d}.DEF {">>" if i else ">"} IMPLIB.LOG')
    bat += ['b:\\bin\\tlink @BUILD.LNK > LINK.LOG', 'if errorlevel 1 goto failed', 'echo 0 > LINK.RC', 'goto done',
            ':failed', 'echo 1 > LINK.RC', ':done', 'exit']
    put('RUN.BAT', bat)


if __name__ == '__main__':
    main()
