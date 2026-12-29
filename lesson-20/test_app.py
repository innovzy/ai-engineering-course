"""Tests without the AI: they are free and take a second. Usage: python -m unittest -v test_app"""
import os, tempfile, time, unittest
from pathlib import Path

os.environ["LOG_FILE"] = str(Path(tempfile.mkdtemp()) / "test.jsonl")
import assistant as a

a.print = lambda *args, **more: None  # no log lines on the screen


def good_ai(question):
    return "Every 4 years.", 500, 10


def broken_ai(question):
    raise TimeoutError("my secret address")


class TestAssistant(unittest.TestCase):
    def setUp(self):
        a.LOG.unlink(missing_ok=True)

    def test_answer_and_log(self):
        self.assertEqual(a.answer("A new laptop?", [], good_ai), "Every 4 years.")
        row = a.read_log()[0]
        self.assertEqual((row["status"], row["tokens"]), ("ok", 510))
        self.assertNotIn("laptop", a.LOG.read_text())  # the question is not in the log

    def test_long_question(self):
        self.assertIn("at most", a.answer("x" * 301, [], good_ai))

    def test_user_limit(self):
        times = []
        texts = [a.answer("Hello?", times, good_ai) for _ in range(6)]
        self.assertIn("wait one minute", texts[5])
        self.assertEqual(texts[4], "Every 4 years.")

    def test_old_questions(self):
        self.assertEqual(a.answer("Hello?", [time.time() - 61] * 9, good_ai), "Every 4 years.")

    def test_day_limit(self):
        for _ in range(a.MAX_PER_DAY):
            a.write_log(status="ok", seconds=1)
        self.assertIn("closed for today", a.answer("Hello?", [], good_ai))

    def test_ai_is_broken(self):
        self.assertIn("try again later", a.answer("Hello?", [], broken_ai, wait=0))
        self.assertEqual(a.read_log()[0]["reason"], "TimeoutError")
        self.assertNotIn("secret", a.LOG.read_text())


if __name__ == "__main__":
    unittest.main()
