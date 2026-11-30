import subprocess
import sys
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "fibonacci.py"


def run_cli(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        capture_output=True,
        text=True,
        check=False,
    )


class FibonacciCliTests(unittest.TestCase):
    def test_prints_requested_numbers(self) -> None:
        result = run_cli("5")

        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "0\n1\n1\n2\n3\n")
        self.assertEqual(result.stderr, "")

    def test_rejects_negative_count(self) -> None:
        result = run_cli("-1")

        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, "")
        self.assertEqual(result.stderr, "error: n must be non-negative\n")

    def test_rejects_unexpected_arguments(self) -> None:
        result = run_cli("3", "unexpected")

        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, "")
        self.assertEqual(
            result.stderr,
            "error: expected at most one positional argument\n",
        )


if __name__ == "__main__":
    unittest.main()
