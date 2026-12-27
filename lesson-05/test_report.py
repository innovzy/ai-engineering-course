import unittest
from report import make_report


class TestMakeReport(unittest.TestCase):

    # Rule 1: Team names are case-insensitive and ignore whitespace
    def test_team_normalization(self):
        rows = [
            {"ticket_id": "1", "team": "finance", "hours": "2"},
            {"ticket_id": "2", "team": " Finance ", "hours": "4"}
        ]

        report = make_report(rows)

        self.assertEqual(len(report), 1)
        self.assertEqual(report["finance"]["tickets"], 2)
        self.assertEqual(report["finance"]["average_hours"], 3.0)

    # Rule 2: Each ticket is counted only once
    def test_duplicate_tickets(self):
        rows = [
            {"ticket_id": "1", "team": "Support", "hours": "2"},
            {"ticket_id": "1", "team": "Support", "hours": "8"},
            {"ticket_id": "2", "team": "Support", "hours": "4"}
        ]

        report = make_report(rows)

        self.assertEqual(report["support"]["tickets"], 2)
        self.assertEqual(report["support"]["average_hours"], 3.0)

    # Rule 3: Missing hours count as tickets but not in the average
    def test_missing_hours(self):
        rows = [
            {"ticket_id": "1", "team": "Support", "hours": "2"},
            {"ticket_id": "2", "team": "Support", "hours": ""},
            {"ticket_id": "3", "team": "Support", "hours": "4"}
        ]

        report = make_report(rows)

        self.assertEqual(report["support"]["tickets"], 3)
        self.assertEqual(report["support"]["average_hours"], 3.0)
        self.assertEqual(report["support"]["missing_hours"], 1)


if __name__ == "__main__":
    unittest.main()
