# Exemple : python3.10 scheduling.py thibaud 2025-12-01
import sys
from datetime import datetime


class Schedule:
    team: str
    developer: str
    date: str
    status: str  # 'approved' | 'rejected'

    def __init__(self, team: str, developer: str, date: str, status: str):
        self.team = team
        self.developer = developer
        self.date = date
        self.status = status

    def __repr__(self):
        return (
            f"Schedule(team='{self.team}', developer='{self.developer}', "
            f"date='{self.date}', status='{self.status}')"
        )


class Scheduling:

    TEAMS = {
        "squad_1": {
            "lead_devs": ["alexandre", "wahid"],
            "developers": ["thierry", "xavier", "guillaume", "nesrine"]
        },
        "squad_2": {
            "lead_devs": ["thibaud", "jean-christophe"],
            "developers": ["olivier", "mustapha", "lucile", "thomas"]
        }
    }

    def __init__(self):
        self.schedule = []

    def add(self, developer: str, date: str) -> bool:
        team = self._find_team_by_developer(developer)
        if not team:
            raise Exception(f"Developer '{developer}' not found in any team")

        try:
            datetime.strptime(date, "%Y-%m-%d")
        except ValueError:
            raise Exception(f"Invalid date format: '{date}'. Expected YYYY-MM-DD")

        status = "approved" if self._can_be_absent(team, developer, date) else "rejected"
        self.schedule.append(Schedule(team=team, developer=developer, date=date, status=status))
        print(f"Request {status}: {developer} on {date}")
        return status == "approved"

    def list(self):
        if not self.schedule:
            print("No schedules")
            return
        for s in self.schedule:
            print(s)

    def _find_team_by_developer(self, developer: str) -> str | None:
        for team, members in self.TEAMS.items():
            if developer in members["lead_devs"] or developer in members["developers"]:
                return team

    def _can_be_absent(self, team: str, developer: str, date: str) -> bool:
        members = self.TEAMS[team]
        total_leads = len(members["lead_devs"])
        total_devs = len(members["developers"])

        approved_on_date = [
            s for s in self.schedule
            if s.team == team and s.date == date and s.status == "approved"
        ]
        absent_leads = sum(1 for s in approved_on_date if s.developer in members["lead_devs"])
        absent_devs = sum(1 for s in approved_on_date if s.developer in members["developers"])

        if developer in members["lead_devs"]:
            absent_leads += 1
        else:
            absent_devs += 1

        # At least 1 lead and at least half the developers must remain
        return (total_leads - absent_leads) >= 1 and (total_devs - absent_devs) >= total_devs // 2


if __name__ == '__main__':
    if len(sys.argv) != 3:
        raise Exception("Developer and date are required")

    scheduling = Scheduling()
    scheduling.add(developer=sys.argv[1], date=sys.argv[2])
    scheduling.list()
