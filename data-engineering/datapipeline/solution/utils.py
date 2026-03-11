from __future__ import annotations
from datetime import datetime
from typing import Optional

def build_race_datetime(date_value: str, time_value: Optional[str]) -> str:
    """
    Return race datetime in ISO format (YYYY-MM-DDTHH:MM:SS.000).
    Missing time values default to 00:00:00.
    """
    time_str = "00:00:00" if time_value is None or str(time_value).strip() == "" or str(time_value).lower() == "nan" else str(time_value)
    dt = datetime.strptime(f"{date_value} {time_str}", "%Y-%m-%d %H:%M:%S")
    return dt.strftime("%Y-%m-%dT%H:%M:%S.000")


def lap_time_to_seconds(lap_time: Optional[str]) -> Optional[float]:
    """
    Convert a lap time in format MM:SS.s to total seconds.
    Example: '01:29.4' -> 89.4
    """
    if lap_time is None:
        return None

    lap_time = str(lap_time).strip()
    if lap_time == "" or lap_time.lower() == "nan":
        return None

    minutes_str, seconds_str = lap_time.split(":")
    return int(minutes_str) * 60 + float(seconds_str)