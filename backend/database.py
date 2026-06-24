import sqlite3

def initialize_database(db_path):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS runs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp TEXT,
        duration REAL,
        status TEXT
    )
    """)

    conn.commit()
    conn.close()


def record_run(db_path, duration, status):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO runs (timestamp, duration, status) VALUES (datetime('now'), ?, ?)",
        (duration, status)
    )

    conn.commit()
    conn.close()


def get_metrics_summary(db_path):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM runs")
    total_runs = cursor.fetchone()[0]

    conn.close()

    return {
        "total_runs": total_runs
    }