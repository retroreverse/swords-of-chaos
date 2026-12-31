"""Build the byte-exact muichaos.DLL from C with the original Borland tools.

BCC32 5.0 compiles the 28 units of src/nt unchanged, in the link order of
nt_manifest.json; TLINK32 links them with the genuine startup object, runtime
import library and Worldgroup SDK import libraries on a private Wine session
clock, so the linker stamps the archived PE time.  Nothing is patched after
the link.
"""
import os
import hashlib
import json
import re
import sys
from pathlib import Path

from config import BC, HERE, LINK_BC, OUTPUT, ROOT, SDK, TARGET, TARGET_SHA256
import borland
import verify_exact

CFLAGS = ['-c', '-3', '-Od', '-k-', '-a4', '-d', '-K', '-w-', '-DGCWINNT']
LIBRARIES = [LINK_BC / 'LIB/CW32MTI.LIB', LINK_BC / 'LIB/IMPORT32.LIB',
             SDK / 'wgserver.lib', SDK / 'galgsbl.lib']
DEF = 'LIBRARY MUICHAOS\n'
_manifest = ROOT / 'nt_manifest.json'
UNITS = ([u['name'] for u in json.loads(_manifest.read_text())['units']]
         if _manifest.exists()
         else sorted(p.stem for p in (HERE.parent / 'src').glob('*.C')))


def check_sources():
    """Reject inline assembly and data written as numeric byte dumps."""
    files = [p for d in ('src/nt', 'sdk') for p in sorted((ROOT / d).iterdir())
             if p.suffix.lower() in ('.c', '.h')]
    for path in files:
        text = path.read_text(encoding='latin-1')
        text = re.sub(r'/\*.*?\*/', ' ', text, flags=re.S)
        text = re.sub(r'//[^\n]*', ' ', text)
        # Mask literals only for the assembly check: game text may say "asm".
        code = re.sub(r'"(?:\\.|[^"\\\n])*"', '""', text)
        assert not re.search(r'\b(?:asm|__asm|_asm|__emit__)\b', code), path
        assert not re.search(r'(?:\b0[xX][0-9a-fA-F]{1,2}\s*,\s*){2}0[xX][0-9a-fA-F]{1,2}\b', code), path
        assert not re.search(r'(?:\\x[0-9a-fA-F]{1,2}){3}|(?:\\[0-7]{3}){3}', text), path
        if path.parent.name == 'nt':        # game sources: no storage without a type of its own
            assert not re.search(r'\b(?:unsigned char|BYTE|UCHAR)\s+\w+\s*\[|\b(?:unk|bss)_\w+', code), path
    print('ZERO_ASM, no hex byte arrays:', len(files), 'C and header files')


def main(clock=True, patched=False):
    if not patched:
        assert hashlib.sha256(TARGET.read_bytes()).hexdigest() == TARGET_SHA256
    src_dir = HERE.parent / 'src' if (HERE.parent / 'src').exists() else ROOT / 'src/nt'
    sdk_inc = Path(os.environ.get('RETRO_WORKSPACE', '.')) / 'reconstructions/lord-nt-decomp/vendor/inc'
    if not patched:
        check_sources()
    borland.bcc32([src_dir / (u + '.C') for u in UNITS], HERE / 'OBJ', CFLAGS,
                  [src_dir, sdk_inc, BC / 'INCLUDE'], 'UNITS.LOG')
    (HERE / 'MUICHAOS.DEF').write_text(DEF)
    objects = [LINK_BC / 'LIB/C0D32.OBJ'] + [HERE / 'OBJ' / (u + '.obj') for u in UNITS]
    stem = Path(OUTPUT).stem
    (HERE / 'EXACT.RSP').write_text(
        '-V3.10 -Tpd -ap -m -s -L' + borland.win(LINK_BC / 'LIB') + ' ' +
        '+'.join(map(borland.win, objects)) + ',' + borland.win(HERE / OUTPUT) + ',' +
        borland.win(HERE / (stem + '.MAP')) + ',' +
        '+'.join(map(borland.win, LIBRARIES)) + ',' +
        borland.win(HERE / 'MUICHAOS.DEF') + '\n')
    borland.tlink32(HERE / 'EXACT.RSP', HERE / OUTPUT, 'EXACT.LOG', clock)
    if patched:
        print('PATCHED_BUILD_OK:', HERE / OUTPUT)
        return 0
    return verify_exact.main()


if __name__ == '__main__':
    raise SystemExit(main('--no-clock' not in sys.argv, '--patched' in sys.argv))
