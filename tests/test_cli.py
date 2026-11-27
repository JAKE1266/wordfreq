import os
import subprocess
import sys
import unittest


ENV = {**os.environ, "PYTHONIOENCODING": "cp1252", "PYTHONUTF8": "0"}


def run_cli(*args, stdin=""):
    return subprocess.run(
        [sys.executable, "-m", "jakewordfreq", *args],
        input=stdin.encode("utf-8"),
        capture_output=True,
        env=ENV,
    )


class TestCliEncoding(unittest.TestCase):
    def test_version_under_legacy_encoding(self):
        result = run_cli("--version")
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout.rstrip(b"\r\n"), b"jakewordfreq 1.0.1")
        self.assertEqual(result.stderr, b"")

    def test_help_under_legacy_encoding(self):
        result = run_cli("--help")
        self.assertEqual(result.returncode, 0)
        self.assertIn("中英混排", result.stdout.decode("utf-8"))
        self.assertEqual(result.stderr, b"")

    def test_chinese_table_under_legacy_encoding(self):
        result = run_cli("--top", "3", stdin="你好 世界 你好")
        self.assertEqual(result.returncode, 0)
        output = result.stdout.decode("utf-8")
        self.assertIn("你好", output)
        self.assertIn("共 6 个不同的词", output)
        self.assertEqual(result.stderr, b"")

    def test_error_under_legacy_encoding(self):
        result = run_cli("--top", "-1", stdin="abc")
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, b"")
        stderr = result.stderr.decode("utf-8")
        self.assertIn("--top 不能为负", stderr)
        self.assertNotIn("Traceback", stderr)


if __name__ == "__main__":
    unittest.main()
