from __future__ import annotations

import os
import requests
from datetime import datetime, timedelta
from typing import List

from models.types import Match


class FootballProvider:
    """
    Fetches football matches. If API_FOOTBALL_KEY is set, uses API-Football v3.
    Otherwise returns a simple mock list for the next day.
    """

    def __init__(self) -> None:
        self.api_key = os.getenv("API_FOOTBALL_KEY")
        self.base_url = os.getenv("API_FOOTBALL_BASE_URL", "https://v3.football.api-sports.io")

    def get_matches(self, for_date: datetime | None = None) -> List[Match]:
        if self.api_key:
            return self._get_matches_from_api(for_date)
        return self._get_mock_matches(for_date)

    def _get_matches_from_api(self, for_date: datetime | None) -> List[Match]:
        date_str = (for_date or datetime.utcnow()).strftime("%Y-%m-%d")
        url = f"{self.base_url}/fixtures"
        headers = {"x-apisports-key": self.api_key}
        params = {"date": date_str}
        resp = requests.get(url, headers=headers, params=params, timeout=20)
        resp.raise_for_status()
        data = resp.json().get("response", [])
        matches: List[Match] = []
        for item in data:
            fixture = item.get("fixture", {})
            teams = item.get("teams", {})
            league = item.get("league", {})
            matches.append(
                Match(
                    id=str(fixture.get("id")),
                    utcDate=fixture.get("date"),
                    homeTeam=teams.get("home", {}).get("name", "Home"),
                    awayTeam=teams.get("away", {}).get("name", "Away"),
                    competition=league.get("name", "Competition"),
                    venue=(fixture.get("venue") or {}).get("name", "TBD"),
                    status=(fixture.get("status") or {}).get("long", "Scheduled"),
                )
            )
        return matches

    def _get_mock_matches(self, for_date: datetime | None) -> List[Match]:
        base = (for_date or datetime.utcnow()).replace(hour=12, minute=0, second=0, microsecond=0)
        return [
            Match(
                id="1001",
                utcDate=(base + timedelta(hours=2)).isoformat() + "Z",
                homeTeam="FC Example",
                awayTeam="Demo United",
                competition="Mock League",
                venue="Sample Stadium",
                status="Scheduled",
            ),
            Match(
                id="1002",
                utcDate=(base + timedelta(hours=5)).isoformat() + "Z",
                homeTeam="Test City",
                awayTeam="Placeholder Rovers",
                competition="Mock League",
                venue="Placeholder Park",
                status="Scheduled",
            ),
        ]


