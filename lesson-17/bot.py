"""The chatbot that we test. It answers questions about a small company handbook."""
import sys
from pathlib import Path
from ai import ask

HERE = Path(__file__).parent
HANDBOOK = (HERE / "handbook.txt").read_text(encoding="utf-8")


def answer(question, version="v1"):
    rules = (HERE / f"prompt_{version}.txt").read_text(encoding="utf-8")
    return ask(rules + "\n\nHandbook:\n" + HANDBOOK, question).output_text.strip()


if __name__ == "__main__":
    print(answer(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "v1"))
