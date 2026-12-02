import contextlib
import importlib.util
import io
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills" / "visit-question-card" / "scripts" / "check.py"
EXAMPLE = ROOT / "skills" / "visit-question-card" / "examples" / "input.json"


def load():
    spec = importlib.util.spec_from_file_location("gate_visit_question_card", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class GateTests(unittest.TestCase):
    def test_example_passes(self):
        result = load().check(json.loads(EXAMPLE.read_text(encoding="utf-8")))
        self.assertTrue(result["pass"], result["violations"])

    def test_hard_rule(self):
        packet = {'anchor': 'knee note',
 'fact': 'for Ada',
 'draft': 'What does the knee note mean for Ada, grade 4?'}
        result = load().check(packet)
        self.assertFalse(result["pass"])
        self.assertTrue(any("digit" in item for item in result["violations"]), result["violations"])

    def test_cli_usage(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(load().main([]), 2)


if __name__ == "__main__":
    unittest.main()
