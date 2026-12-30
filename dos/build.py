"""Build MUICHAOS.DLL from SRC/, headless (Borland C++ 3.1 BCC and IMPLIB, TLINK 5.1).

    python3 build/whole-dll/build.py

Exits 0 only if every object compiled, TLINK returned 0 and MUICHAOS.DLL exists.
Run compare.py afterwards for the comparison with the original.
"""
import sys
from pathlib import Path
import dos, prepare

HERE = Path(__file__).resolve().parent
prepare.main()
for pat in ('*.OBJ', '*.LOG', '*.LIB', '*.MAP', '*.DLL', 'LINK.RC'):
    for stale in HERE.glob(pat): stale.unlink()
rc = dos.run(HERE, 'RUN.BAT', 1500)
read = lambda n: (HERE / n).read_text('cp437', 'replace') if (HERE / n).exists() else ''
bad = 0
for o in prepare.OBJECTS:
    lines = read(o + '.LOG').splitlines()
    errs = [l for l in lines if l.startswith(('Error', 'Fatal'))]
    obj = (HERE / (o + '.OBJ')).exists()
    bad += bool(errs or not obj)
    print(f'{o}: {len(errs)} errors, {sum(l.startswith("Warning") for l in lines)} warnings, object {"made" if obj else "MISSING"}')
    for l in errs[:10]: print('   ', l)
link = [l for l in read('LINK.LOG').splitlines() if l.strip()]
code = read('LINK.RC').strip() or '?'
print(f'dosbox exit {rc}; TLINK exit {code}')
for l in link[:40]: print('   ', l)
ok = rc == 0 and code == '0' and not bad and not any(l.startswith(('Error', 'Fatal')) for l in link) and (HERE / 'MUICHAOS.DLL').exists()
sys.exit(0 if ok else 1)
