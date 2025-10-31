from __future__ import annotations

from random import random


class PredictionService:
    """Very simple heuristic predictor as a placeholder.

    - Slight home advantage
    - Some randomness
    - Returns probabilities adding up to 1.0
    """

    def predict(self, home_team: str, away_team: str) -> dict:
        base_home = 0.40
        base_draw = 0.28
        base_away = 0.32

        jitter = (random() - 0.5) * 0.10  # ±5%
        home = max(0.0, base_home + 0.03 + jitter)
        away = max(0.0, base_away - 0.01 - jitter / 2)
        draw = max(0.0, base_draw - 0.02)

        total = home + draw + away
        home /= total
        draw /= total
        away /= total

        return {
            "homeTeam": home_team,
            "awayTeam": away_team,
            "probabilities": {
                "homeWin": round(home, 3),
                "draw": round(draw, 3),
                "awayWin": round(away, 3),
            },
            "model": "simple-heuristic-v1",
        }


