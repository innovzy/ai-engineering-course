import csv
import sys
from collections import defaultdict


def make_report(rows):
    teams = defaultdict(lambda: {
        "tickets": 0,
        "total_hours": 0.0,
        "hours_count": 0,
        "missing_hours": 0
    })

    # Track ticket IDs across the entire file
    seen_tickets = set()

    for row in rows:
        team = row["team"].strip().casefold()
        ticket_id = row["ticket_id"].strip()
        hours = row["hours"].strip()

        if not team or not ticket_id:
            continue

        # Skip tickets already counted in another team
        if ticket_id in seen_tickets:
            continue

        seen_tickets.add(ticket_id)

        data = teams[team]
        data["tickets"] += 1

        # Count missing hours but exclude them from the average
        if not hours:
            data["missing_hours"] += 1
        else:
            data["total_hours"] += float(hours)
            data["hours_count"] += 1

    report = {}

    for team, data in teams.items():
        count = data["hours_count"]

        report[team] = {
            "tickets": data["tickets"],
            "average_hours": (
                data["total_hours"] / count if count else 0.0
            ),
            "missing_hours": data["missing_hours"]
        }

    return report


def main():
    if len(sys.argv) != 2:
        print("Usage: python report.py filename.csv")
        sys.exit(1)

    with open(sys.argv[1], newline="") as file:
        rows = csv.DictReader(file)
        report = make_report(rows)

    print(f"{'Team':<15} {'Tickets':<10} {'Avg Hours':<12} {'Missing'}")

    for team, data in sorted(report.items()):
        print(
            f"{team:<15} "
            f"{data['tickets']:<10} "
            f"{data['average_hours']:<12.2f} "
            f"{data['missing_hours']}"
        )


if __name__ == "__main__":
    main()
