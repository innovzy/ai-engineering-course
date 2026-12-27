import unittest
from report import make_report


class TestMyRule(unittest.TestCase):

    # The same ticket was moved from HR to IT: it is still one ticket
    def test_same_ticket_in_two_teams(self):
        rows = [
            {"ticket_id": "T09", "team": "HR", "hours": "2"},
            {"ticket_id": "T09", "team": "IT", "hours": "2"}
        ]

        report = make_report(rows)

        total = sum(team["tickets"] for team in report.values())
        self.assertEqual(total, 1)


if __name__ == "__main__":
    unittest.main()
