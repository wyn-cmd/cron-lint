import unittest
import cronlint

class TestEnv(unittest.TestCase):
    def test_duplicate_env(self):
        text = "VAR=1\nVAR=2\n* * * * * cmd"
        findings = cronlint.lint_text(text)
        self.assertTrue(any(f.code == "duplicate-env" for f in findings))

if __name__ == '__main__':
    unittest.main()
