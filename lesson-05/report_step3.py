import csv
import sys
from collections import defaultdict


def make_report(rows):
    teams = defaultdict(lambda: {
        "ticket_ids": set(),
        "total_hours": 0.0,
        "hours_count": 0,
        "missing_hours": 0
    })

    for row in rows:
        team = row["team"].strip().casefold()
        ticket_id = row["ticket_id"].strip()
        hours = row["hours"].strip()

        if not team or not ticket_id:
            continue

        data = teams[team]

        # Count each ticket only once per team
        if ticket_id in data["ticket_ids"]:
            continue

        data["ticket_ids"].add(ticket_id)

        # Include missing hours in the ticket count, not the average
        if not hours:
            data["missing_hours"] += 1
        else:
            data["total_hours"] += float(hours)
            data["hours_count"] += 1

    report = {}

    for team, data in teams.items():
        count = len(data["ticket_ids"])
        hours_count = data["hours_count"]

        report[team] = {
            "tickets": count,
            "average_hours": (
                data["total_hours"] / hours_count
                if hours_count else 0.0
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
