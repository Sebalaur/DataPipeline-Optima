from solution.utils import build_race_datetime, lap_time_to_seconds

def test_build_race_datetime_with_time():
    assert build_race_datetime("2024-07-07", "14:00:00") == "2024-07-07T14:00:00.000"

def test_build_race_datetime_without_time():
    assert build_race_datetime("2024-07-07", None) == "2024-07-07T00:00:00.000"

def test_lap_time_to_seconds():
    assert lap_time_to_seconds("01:29.4") == 89.4

def test_lap_time_to_seconds_none():
    assert lap_time_to_seconds(None) is None