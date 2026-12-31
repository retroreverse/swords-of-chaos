"""Diagnostic: first differing runs per section, as virtual addresses."""
import os
import sys
from pathlib import Path
sys.path.insert(0, os.path.join(os.environ.get('RETRO_WORKSPACE', '.'), 'reconstructions/lord-nt-decomp/vendor'))
import pefile
from config import HERE, OUTPUT, TARGET
a, b = pefile.PE(str(TARGET)), pefile.PE(str(HERE / OUTPUT))
sec = [('HDR', 0, a.__data__[:1536], b.__data__[:1536])]
sec += [(s.Name.rstrip(b'\0').decode(), s.VirtualAddress + 0x400000, s.get_data(), t.get_data())
        for s, t in zip(a.sections, b.sections)]
for name, va, x, y in sec:
    d = [i for i in range(min(len(x), len(y))) if x[i] != y[i]]
    print(name, len(d), 'sizes', len(x), len(y))
    last = -99
    shown = 0
    for i in d:
        if i > last + 8 and shown < 14:
            print('  %#x' % (va + i), x[i:i+16].hex(), y[i:i+16].hex(), x[i:i+16], y[i:i+16]); shown += 1
        last = i
