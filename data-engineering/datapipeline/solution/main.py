from __future__ import annotations
from pathlib import Path
from pipeline import build_race_stats, load_data, write_yearly_json_files

def main() -> None:
    project_root = Path(__file__).resolve().parent.parent
    races_path = project_root / "source-data" / "races.csv"
    results_path = project_root / "source-data" / "results.csv"
    output_dir = project_root / "results"
    races_df, results_df = load_data(races_path, results_path)
    stats_df = build_race_stats(races_df, results_df)
    write_yearly_json_files(stats_df, output_dir)

    print(f"Generated yearly JSON files in: {output_dir}")

if __name__ == "__main__":
    main()