import csv
import sys
from collections import defaultdict

# Store ticket counts and total hours for each team
teams = defaultdict(lambda: [0, 0.0])

# Read the CSV file provided on the command line
with open(sys.argv[1], newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        team = row["team"].strip()
        hours = row["hours"].strip()

        # Skip rows with missing team or hours
        if not team or not hours:
            continue

        teams[team][0] += 1
        teams[team][1] += float(hours)

# Print the summary for each team
print(f"{'Team':<15} {'Tickets':<10} {'Average Hours'}")

for team, (count, total_hours) in sorted(teams.items()):
    average = total_hours / count
    print(f"{team:<15} {count:<10} {average:.2f}")
