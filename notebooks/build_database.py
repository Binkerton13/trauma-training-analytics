from pathlib import Path

import pandas as pd
from sqlalchemy import create_engine

ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw"
PROCESSED_DIR = ROOT / "data" / "processed"
SQL_DIR = ROOT / "sql"
DB_PATH = PROCESSED_DIR / "trauma_training.db"

# mapping for filenames -> table names when names differ from SQL references
TABLE_NAME_MAP = {"trainee_cohort_assignment": "trainee_cohort_assignments"}


def ensure_dirs():
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)


def load_csvs_to_sqlite(db_uri: str):
    engine = create_engine(db_uri)
    csv_files = sorted(RAW_DIR.glob("*.csv"))
    if not csv_files:
        print("No CSV files found in", RAW_DIR)
    for csv in csv_files:
        try:
            df = pd.read_csv(csv)
        except Exception as e:
            print(f"Failed to read {csv}: {e}")
            continue
        stem = csv.stem
        table_name = TABLE_NAME_MAP.get(stem, stem)
        print(f"Writing {csv.name} -> table `{table_name}` ({len(df)} rows)")
        df.to_sql(table_name, engine, if_exists="replace", index=False)
    return engine


def execute_sql_scripts(engine):
    # Use raw connection to run executescript for full SQL script execution
    conn = engine.raw_connection()
    cursor = conn.cursor()
    sql_files = sorted(SQL_DIR.glob("*.sql"))
    if not sql_files:
        print("No SQL files found in", SQL_DIR)
    for sql_file in sql_files:
        print("Executing", sql_file.name)
        with open(sql_file, "r", encoding="utf-8") as f:
            sql = f.read()
        try:
            cursor.executescript(sql)
            conn.commit()
        except Exception as e:
            print(f"Error executing {sql_file.name}: {e}")
    cursor.close()
    conn.close()


def export_readiness(engine):
    try:
        df = pd.read_sql_query("SELECT * FROM readiness_v", engine)
    except Exception as e:
        print("Failed to read view `readiness_v` from DB:", e)
        return
    out_csv = PROCESSED_DIR / "readiness_scores.csv"
    df.to_csv(out_csv, index=False)
    print(f"Wrote readiness scores to {out_csv}")


def main():
    ensure_dirs()
    db_uri = f"sqlite:///{DB_PATH}"
    print("Loading CSVs into SQLite database at:", DB_PATH)
    engine = load_csvs_to_sqlite(db_uri)
    print("Executing SQL view scripts from:", SQL_DIR)
    execute_sql_scripts(engine)
    print("Exporting readiness scores to CSV")
    export_readiness(engine)
    print("Done.")


if __name__ == "__main__":
    main()
