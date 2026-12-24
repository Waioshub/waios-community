import json
import tempfile
import unittest
from pathlib import Path
from verify import verify

class EvidenceTests(unittest.TestCase):
    def test_cases(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / 'case.json'
            for observed, passed in [(391, True), (427, False), ('391', False)]:
                p.write_text(json.dumps({'expected':391,'observed':observed}))
                self.assertEqual(verify(p)['passed'], passed)

if __name__ == '__main__':
    unittest.main()
