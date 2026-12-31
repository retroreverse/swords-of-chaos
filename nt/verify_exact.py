"""Compare the linked DLL with the archived target, by PE region."""
import os
from pathlib import Path
import hashlib
import json
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(Path(os.environ.get('RETRO_WORKSPACE', '.')) / 'reconstructions/lord-nt-decomp/vendor'))
import pefile

from config import TARGET, OUTPUT


def differences(a, b):
    return sum(x != y for x, y in zip(a, b)) + abs(len(a) - len(b))


def main(candidate_path=None):
    candidate_path = Path(candidate_path) if candidate_path else HERE / OUTPUT
    target = TARGET.read_bytes()
    candidate = candidate_path.read_bytes()
    original = pefile.PE(data=target)
    rebuilt = pefile.PE(data=candidate)
    built = {s.Name.rstrip(b'\0').decode(): s for s in rebuilt.sections}
    header = min(original.sections[0].PointerToRawData,
                 rebuilt.sections[0].PointerToRawData)
    regions = [{'name': 'PE header', 'target_bytes': header,
                'candidate_bytes': header,
                'byte_differences': differences(target[:header], candidate[:header])}]
    for section in original.sections:
        name = section.Name.rstrip(b'\0').decode()
        a = section.get_data()
        b = built[name].get_data() if name in built else b''
        regions.append({'name': name, 'target_bytes': len(a),
                        'candidate_bytes': len(b),
                        'byte_differences': differences(a, b)})
    result = {
        'target': str(TARGET), 'candidate': str(candidate_path),
        'target_sha256': hashlib.sha256(target).hexdigest(),
        'candidate_sha256': hashlib.sha256(candidate).hexdigest(),
        'target_bytes': len(target), 'candidate_bytes': len(candidate),
        'whole_file_byte_differences': differences(target, candidate),
        'identical': target == candidate,
        'target_timestamp': hex(original.FILE_HEADER.TimeDateStamp),
        'candidate_timestamp': hex(rebuilt.FILE_HEADER.TimeDateStamp),
        'regions': regions,
    }
    if candidate_path == HERE / OUTPUT:
        (HERE / 'exact-result.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))
    return 0 if result['identical'] else 1


if __name__ == '__main__':
    raise SystemExit(main(*sys.argv[1:2]))
