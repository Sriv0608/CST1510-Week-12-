"""
load_data.py - Week 10: fill the database. Safe to run again.

Run it:  python load_data.py
"""

from pathlib import Path

from app_model.db import connect_database
from app_model.records import load_csv
from app_model.schema import create_dataset_tables, create_user_table
from app_model.users import migrate_users_file

DATA_FOLDER = Path(__file__).parent / "DATA"


if __name__ == "__main__":
    conn = connect_database()
    create_user_table(conn)

    cur = conn.cursor()
    cur.execute("DROP TABLE IF EXISTS it")
    cur.execute("DROP TABLE IF EXISTS cybersecurity")
    cur.execute("DROP TABLE IF EXISTS ai")
    conn.commit()
    create_dataset_tables(conn)

    seed = {
        "it": [
            ("Laptop-01", "Hardware", "Active", "Medium", 5.0),
            ("Server-01", "Infrastructure", "Active", "High", 9.0),
            ("Printer-02", "Hardware", "Maintenance", "Low", 2.0),
            ("VPN Gateway", "Network", "Active", "High", 8.0),
        ],
        "cybersecurity": [
            ("Phishing email", "High", "Investigating", "Finance mailbox", 8.0),
            ("Failed login attempts", "Medium", "Monitoring", "User account", 5.0),
            ("Malware detection", "Critical", "Contained", "Endpoint-12", 10.0),
            ("Firewall misconfiguration", "Medium", "Resolved", "Edge firewall", 6.0),
        ],
        "ai": [
            ("Classifier-v1", "Incident classification", 0.91, "Active"),
            ("Risk Model-v2", "Risk prediction", 0.87, "Testing"),
            ("Chat Assistant", "Data questions", 0.94, "Active"),
            ("Anomaly Detector", "Threat detection", 0.89, "Testing"),
        ],
    }

    for table, rows in seed.items():
        cur = conn.cursor()
        cur.execute(f"DELETE FROM {table}")
        placeholders = ", ".join("?" for _ in rows[0])
        cur.executemany(f"INSERT INTO {table} VALUES ({placeholders})", rows)
    conn.commit()
    print("Loaded IT, Cybersecurity, and AI placeholder datasets.")

    moved = migrate_users_file(conn, DATA_FOLDER / "users.txt")
    print(f"Moved {moved} user(s) from users.txt into the users table.")
    conn.close()