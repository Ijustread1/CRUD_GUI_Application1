import sqlite3
from contextlib import closing
from pathlib import Path


# Store the database beside this Python file.
DB_PATH = Path(__file__).resolve().with_name("cybersecurity_incidents.db")


def initialize_database():
    with closing(sqlite3.connect(DB_PATH)) as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS cybersecurity_incidents (
                incident_id INTEGER PRIMARY KEY,
                incident_type TEXT NOT NULL,
                severity TEXT NOT NULL,
                status TEXT NOT NULL
            )
        """)
        connection.commit()


def add_incident(incident_type, severity, status):
    with closing(sqlite3.connect(DB_PATH)) as connection:
        cursor = connection.execute("""
            INSERT INTO cybersecurity_incidents
                (incident_type, severity, status)
            VALUES (?, ?, ?)
        """, (incident_type, severity, status))
        connection.commit()
        return cursor.lastrowid


def get_incidents():
    with closing(sqlite3.connect(DB_PATH)) as connection:
        cursor = connection.execute("""
            SELECT incident_id, incident_type, severity, status
            FROM cybersecurity_incidents
            ORDER BY incident_id
        """)
        return cursor.fetchall()


def update_incident(incident_id, incident_type, severity, status):
    with closing(sqlite3.connect(DB_PATH)) as connection:
        cursor = connection.execute("""
            UPDATE cybersecurity_incidents
            SET incident_type = ?, severity = ?, status = ?
            WHERE incident_id = ?
        """, (incident_type, severity, status, incident_id))
        connection.commit()
        return cursor.rowcount


def delete_incident(incident_id):
    with closing(sqlite3.connect(DB_PATH)) as connection:
        cursor = connection.execute("""
            DELETE FROM cybersecurity_incidents
            WHERE incident_id = ?
        """, (incident_id,))
        connection.commit()
        return cursor.rowcount
