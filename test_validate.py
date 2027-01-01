import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from validate import validate, f1

class TestPool(unittest.TestCase):
    def test_dataset_valid_and_discriminating(self):
        rows, errors, wins = validate(Path(__file__).parent.parent / "data/language_translation_id_en.jsonl")
        self.assertEqual(errors, [])
        self.assertEqual(len(rows), 40)
        self.assertLess(wins, 20)  # documented negative result: lexical F1 cannot judge translation quality
    def test_f1(self):
        self.assertEqual(f1("the cat sat", "the cat sat"), 1.0)
        self.assertEqual(f1("aaa", "bbb"), 0.0)

if __name__ == "__main__":
    unittest.main()
