from __future__ import annotations

from dataclasses import dataclass, asdict


@dataclass
class Match:
    id: str
    utcDate: str
    homeTeam: str
    awayTeam: str
    competition: str
    venue: str
    status: str

    def to_json(self) -> dict:
        return asdict(self)


