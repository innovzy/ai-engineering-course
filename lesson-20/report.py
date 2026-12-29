"""What happened in the app? Usage: python report.py    (alert if a limit is reached: exit code 1)"""
import sys
from collections import Counter
from assistant import read_log

MAX_DOLLARS, MAX_ERRORS, MAX_SECONDS = 0.50, 0.05, 8  # for all lines in the log
rows = read_log()
if not rows:
    sys.exit("The log is empty. Ask the assistant a question first.")
status = Counter(row["status"] for row in rows)
asked = [row for row in rows if row["status"] in ("ok", "error")]
times = sorted(row["seconds"] for row in asked) or [0]
slow = times[int(0.95 * (len(times) - 1))]
errors = status["error"] / max(1, len(asked))
dollars = sum(row.get("dollars", 0) for row in rows)
print("Lines in the log:", len(rows), dict(status))
print(f"Time: middle {times[len(times) // 2]} s, 95% are faster than {slow} s")
print(f"Tokens: {sum(row.get('tokens', 0) for row in rows):,}   Cost on a paid plan: ${dollars:.4f}")
alerts = []
if errors > MAX_ERRORS:
    alerts.append(f"{errors:.0%} errors")
if slow > MAX_SECONDS:
    alerts.append(f"slow answers: {slow} s")
if dollars > MAX_DOLLARS:
    alerts.append(f"cost ${dollars:.2f}")
print("ALERT: " + ", ".join(alerts) if alerts else "Everything looks fine.")
sys.exit(1 if alerts else 0)
