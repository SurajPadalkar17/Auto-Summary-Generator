import sqlite3
from pathlib import Path

DB_PATH = Path("activity_store.db")

CREATE_ACTIVITY_TABLE_SQL = """
CREATE TABLE IF NOT EXISTS activities (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    category TEXT NOT NULL,
    apps TEXT NOT NULL,
    start_time TEXT NOT NULL,
    end_time TEXT NOT NULL,
    duration_seconds REAL NOT NULL
);
"""

CREATE_KNOWLEDGE_TABLE_SQL = """
CREATE TABLE IF NOT EXISTS knowledge (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    topic TEXT NOT NULL,
    summary TEXT NOT NULL,
    confidence REAL NOT NULL,
    source_category TEXT NOT NULL,
    start_time TEXT NOT NULL,
    end_time TEXT NOT NULL
);
"""

class SQLiteStore:
    """
    Single-writer, crash-safe local memory store.
    """

    def __init__(self):
        self.conn = sqlite3.connect(
            DB_PATH,
            check_same_thread=False
        )
        self.conn.execute("PRAGMA journal_mode=WAL;")
        self._create_tables()

    def _create_tables(self):
        with self.conn:
            self.conn.execute(CREATE_ACTIVITY_TABLE_SQL)
            self.conn.execute(CREATE_KNOWLEDGE_TABLE_SQL)

    def save_activity(self, activity):
        with self.conn:
            self.conn.execute(
                """
                INSERT INTO activities
                (category, apps, start_time, end_time, duration_seconds)
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    activity.category,
                    ", ".join(sorted(activity.apps)),
                    activity.start.isoformat(),
                    activity.end.isoformat(),
                    activity.duration_seconds
                )
            )

    def save_knowledge(self, knowledge):
        with self.conn:
            self.conn.execute(
                """
                INSERT INTO knowledge
                (topic, summary, confidence, source_category, start_time, end_time)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    knowledge.topic,
                    knowledge.summary,
                    knowledge.confidence,
                    knowledge.source_category,
                    knowledge.start_time.isoformat(),
                    knowledge.end_time.isoformat()
                )
            )

    def close(self):
        self.conn.close()
