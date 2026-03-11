import pandas as pd
from solution.pipeline import get_winners, get_fastest_laps

def test_get_winners():
    df = pd.DataFrame(
        [
            {"raceId": 1, "driverId": 10, "position": 2, "fastestLapTime": "01:31.0"},
            {"raceId": 1, "driverId": 20, "position": 1, "fastestLapTime": "01:30.0"},
        ]
    )
    winners = get_winners(df)
    assert len(winners) == 1
    assert winners.iloc[0]["Race Winning driverId"] == 20


def test_get_fastest_laps():
    df = pd.DataFrame(
        [
            {"raceId": 1, "driverId": 10, "position": 2, "fastestLapTime": "01:31.0"},
            {"raceId": 1, "driverId": 20, "position": 1, "fastestLapTime": "01:29.9"},
            {"raceId": 1, "driverId": 30, "position": 3, "fastestLapTime": None},
        ]
    )
    fastest = get_fastest_laps(df)
    assert len(fastest) == 1
    assert fastest.iloc[0]["Race Fastest Lap"] == "01:29.9"