import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]

def read(path):
    return json.loads(path.read_text())

class Examples(unittest.TestCase):
    def test_examples(self):
        names = {p.stem for p in (ROOT/'schemas/v1').glob('*.json')}
        self.assertEqual(names, set('ack command telemetry availability status sync event capabilities'.split()))
        for name in names:
            schema = read(ROOT/f'schemas/v1/{name}.json')
            example = read(ROOT/f'examples/{name}.json')
            self.assertTrue(set(schema['required']) <= example.keys() <= schema['properties'].keys())
            self.assertEqual(example['v'], 1)
            self.assertLessEqual(len(json.dumps(example).encode()), 4096)

if __name__ == '__main__':
    unittest.main()
