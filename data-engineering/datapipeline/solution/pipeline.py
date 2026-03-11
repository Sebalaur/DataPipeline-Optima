from __future__ import annotations
import json
from pathlib import Path
import pandas as pd
from solution.utils import build_race_datetime, lap_time_to_seconds

def load_data(races_path: str | Path, results_path: str | Path) -> tuple[pd.DataFrame, pd.DataFrame]:
    races_df = pd.read_csv(races_path)
    results_df = pd.read_csv(results_path)
    return races_df, results_df

def get_winners(results_df: pd.DataFrame) -> pd.DataFrame:
    winners = results_df[results_df["position"] == 1][["raceId", "driverId"]].copy()
    winners = winners.rename(columns={"driverId": "Race Winning driverId"})
    return winners

def get_fastest_laps(results_df: pd.DataFrame) -> pd.DataFrame:
    fastest = results_df[["raceId", "fastestLapTime"]].copy()
    fastest["lap_seconds"] = fastest["fastestLapTime"].apply(lap_time_to_seconds)
    fastest = (
        fastest.dropna(subset=["lap_seconds"])
        .sort_values(["raceId", "lap_seconds"], ascending=[True, True])
        .drop_duplicates(subset=["raceId"], keep="first")
        [["raceId", "fastestLapTime"]]
        .rename(columns={"fastestLapTime": "Race Fastest Lap"})
    )
    return fastest

def build_race_stats(races_df: pd.DataFrame, results_df: pd.DataFrame) -> pd.DataFrame:
    winners_df = get_winners(results_df)
    fastest_laps_df = get_fastest_laps(results_df)

    races = races_df.copy()
    races["Race Datetime"] = races.apply(
        lambda row: build_race_datetime(row["date"], row["time"]),
        axis=1,
    )
    merged = (
        races.merge(winners_df, on="raceId", how="left")
             .merge(fastest_laps_df, on="raceId", how="left")
    )
    merged = merged.rename(
        columns={
            "name": "Race Name",
            "round": "Race Round",
        }
    )
    final_df = merged[
        [
            "year",
            "Race Name",
            "Race Round",
            "Race Datetime",
            "Race Winning driverId",
            "Race Fastest Lap",
        ]
    ].copy()
    final_df["Race Round"] = final_df["Race Round"].astype(int)

    # Winner should be numeric if present
    if final_df["Race Winning driverId"].notna().any():
        final_df["Race Winning driverId"] = final_df["Race Winning driverId"].astype("Int64")
    return final_df.sort_values(["year", "Race Round"], ascending=[True, True])


def write_yearly_json_files(stats_df: pd.DataFrame, output_dir: str | Path) -> None:
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    for year, year_df in stats_df.groupby("year"):
        records = year_df.drop(columns=["year"]).to_dict(orient="records")

        # Convert pandas Int64 to normal Python int / None
        cleaned_records = []
        for record in records:
            cleaned = {}
            for key, value in record.items():
                if pd.isna(value):
                    cleaned[key] = None
                elif key in {"Race Round", "Race Winning driverId"}:
                    cleaned[key] = int(value)
                else:
                    cleaned[key] = value
            cleaned_records.append(cleaned)
        output_file = output_path / f"stats_{year}.json"
        with output_file.open("w", encoding="utf-8") as f:
            json.dump(cleaned_records, f, indent=2, ensure_ascii=False)