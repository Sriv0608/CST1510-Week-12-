"""
schema.py - Week 10: create the tables.
"""


def create_user_table(conn):
    """Create the users table if it is not there yet."""
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id            INTEGER PRIMARY KEY AUTOINCREMENT,
            username      TEXT NOT NULL UNIQUE COLLATE NOCASE,
            password_hash TEXT NOT NULL,
            role          TEXT DEFAULT 'user'
        )
    """)
    conn.commit()


def create_dataset_tables(conn):
    """Create the three project dataset tables."""
    schemas = {
        "it": """
            CREATE TABLE IF NOT EXISTS it (
                asset TEXT NOT NULL,
                category TEXT NOT NULL,
                status TEXT NOT NULL,
                priority TEXT NOT NULL,
                priority_score REAL NOT NULL
            )
        """,
        "cybersecurity": """
            CREATE TABLE IF NOT EXISTS cybersecurity (
                incident TEXT NOT NULL,
                severity TEXT NOT NULL,
                status TEXT NOT NULL,
                affected_system TEXT NOT NULL,
                risk_score REAL NOT NULL
            )
        """,
        "ai": """
            CREATE TABLE IF NOT EXISTS ai (
                model TEXT NOT NULL,
                use_case TEXT NOT NULL,
                accuracy REAL NOT NULL,
                status TEXT NOT NULL
            )
        """,
    }

    cur = conn.cursor()
    for sql in schemas.values():
        cur.execute(sql)
    conn.commit()
