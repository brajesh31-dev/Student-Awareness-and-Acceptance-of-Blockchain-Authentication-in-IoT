import csv
import tempfile
import unittest
from pathlib import Path
from survey import FIELDS, BACKGROUND, ITEMS, load_survey, summarize


class SurveyTests(unittest.TestCase):
    def fixture(self, rows, edit=None):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        path = Path(directory.name) / 'synthetic.csv'
        records = []
        for value in rows:
            r = dict.fromkeys(BACKGROUND, 'Synthetic')
            r['Age'] = '18?21'
            for construct, items in ITEMS.items():
                r.update(dict.fromkeys(items, value))
                r[construct] = value
            records.append(r)
        if edit:
            edit(records[0])
        with path.open('w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(records)
        return path

    def test_valid_and_normalized(self):
        rows = load_survey(self.fixture([1, 3, 5]))
        self.assertEqual(rows[0]['Age'], '18-21')
        report = summarize(rows)
        self.assertEqual(report['n'], 3)
        self.assertEqual(report['constructs']['SA']['mean'], 3)
        self.assertAlmostEqual(report['constructs']['SA']['cronbach_alpha'], 1)
        self.assertAlmostEqual(report['pearson']['SA']['ACC'], 1)
        self.assertNotIn('Age', report)

    def test_bad_item(self):
        with self.assertRaises(ValueError):
            load_survey(self.fixture([1, 3], lambda row: row.update(SA1=6)))

    def test_bad_score(self):
        with self.assertRaises(ValueError):
            load_survey(self.fixture([1, 3], lambda row: row.update(SA=2)))

    def test_missing_item(self):
        with self.assertRaises(ValueError):
            load_survey(self.fixture([1, 3], lambda row: row.update(SA1='')))

    def test_constant_construct(self):
        report = summarize(load_survey(self.fixture([3, 3])))
        self.assertIsNone(report['constructs']['SA']['cronbach_alpha'])
        self.assertIsNone(report['pearson']['SA']['ACC'])
