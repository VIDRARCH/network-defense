import unittest
import json
from pathlib import Path
from review import review, report


class Tests(unittest.TestCase):
    def test_sample(self):
        rows = json.loads(Path("sample.json").read_text())
        self.assertEqual([item[1] for item in review(rows)], ['Unknown', 'Clear', 'Review'])

    def test_invalid(self):
        for value in ([], {}, [None], [{}]):
            with self.assertRaises((ValueError, KeyError)):
                review(value)

    def test_escaping(self):
        self.assertIn("&lt;img", report([("<img>", "Unknown", "A&B")]))

    def test_boundary(self):
        r = dict(kind="approved",source="a",destination="b",protocol="tcp",port=443)
        self.assertEqual(len(review([r,r,dict(r,kind="observed",protocol="udp")])),2)
