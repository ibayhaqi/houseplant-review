import os
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import main


class TestLine(unittest.TestCase):
    def test_within_199_chars(self):
        self.assertLessEqual(len(main.LINE), 199)

    def test_single_line(self):
        self.assertNotIn("\n", main.LINE)

    def test_slogan_present(self):
        self.assertIn("a little more different", main.LINE)

    def test_deterministic_output_mode_644(self):
        outputs = []
        for _ in range(2):
            with tempfile.TemporaryDirectory() as tmp:
                env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
                subprocess.run(
                    [sys.executable, "-P", "-s", "main.py"],
                    check=True,
                    env=env,
                    cwd=os.path.join(os.path.dirname(__file__), ".."),
                )
                path = os.path.join(tmp, "entry.txt")
                self.assertEqual(oct(os.stat(path).st_mode)[-3:], "644")
                outputs.append(open(path, "rb").read())
        self.assertEqual(outputs[0], outputs[1])


if __name__ == "__main__":
    unittest.main()
