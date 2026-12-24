"""Portable experiment evidence verifier; no external dependencies."""
import hashlib
import json
import sys
from pathlib import Path

def verify(path):
    data = json.loads(Path(path).read_text(encoding='utf-8'))
    expected = data['expected']
    observed = data['observed']
    passed = type(expected) is type(observed) and expected == observed
    return {'passed': passed, 'sha256': hashlib.sha256(Path(path).read_bytes()).hexdigest()}

if __name__ == '__main__':
    result = verify(sys.argv[1])
    print(json.dumps(result))
    sys.exit(0 if result['passed'] else 1)
