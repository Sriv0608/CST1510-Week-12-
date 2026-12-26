"""
records.py - Week 10: your API data, stored in the 'records' table.

The table is created from raw.csv, so its columns are whatever your data has.
Each row can be found by its row_id (SQLite's built-in rowid).
"""

import pandas as pd

TABLE = "records"


def _table_name(table):
    if table not in {"records", "it", "cybersecurity", "ai"}:
        raise ValueError("Unknown dataset table")
    return table


def load_csv(conn, csv_path):
    """Copy a CSV file into the records table (replacing what was there). Returns the number of rows."""
    df = pd.read_csv(csv_path)
    df.to_sql(TABLE, conn, if_exists="replace", index=False)
    return len(df)


def get_columns(conn, table=TABLE):
    """The column names of the records table."""
    table = _table_name(table)
    cur = conn.cursor()
    cur.execute(f"SELECT * FROM {table} LIMIT 0")
    return [column[0] for column in cur.description]


def get_all_records(conn, table=TABLE):
    """Every row, as a table, with a row_id column at the front."""
    table = _table_name(table)
    return pd.read_sql(f"SELECT rowid AS row_id, * FROM {table}", conn)


def count_records(conn, table=TABLE):
    table = _table_name(table)
    cur = conn.cursor()
    cur.execute(f"SELECT COUNT(*) FROM {table}")
    return cur.fetchone()[0]


def _check_column(conn, column, table=TABLE):
    """A ? can protect a value but not a column NAME, so names are checked against the real list."""
    table = _table_name(table)
    if column not in get_columns(conn, table):
        raise ValueError(f"Unknown column: {column}")


def search_records(conn, column, text, table=TABLE):
    """Rows where a column contains some text."""
    table = _table_name(table)
    _check_column(conn, column, table)
    sql = f"SELECT rowid AS row_id, * FROM {table} WHERE {column} LIKE ?"
    return pd.read_sql(sql, conn, params=(f"%{text}%",))


def add_record(conn, values, table=TABLE):
    """INSERT one row. 'values' is a dictionary {column: value}."""
    table = _table_name(table)
    for column in values:
        _check_column(conn, column, table)
    names = ", ".join(values)
    marks = ", ".join("?" for _ in values)
    cur = conn.cursor()
    cur.execute(f"INSERT INTO {table} ({names}) VALUES ({marks})", tuple(values.values()))
    conn.commit()


def update_record(conn, row_id, column, value, table=TABLE):
    """UPDATE one value in one row. Returns how many rows changed (0 if the row_id does not exist)."""
    table = _table_name(table)
    _check_column(conn, column, table)
    cur = conn.cursor()
    cur.execute(f"UPDATE {table} SET {column} = ? WHERE rowid = ?", (value, row_id))
    conn.commit()
    return cur.rowcount


def delete_record(conn, row_id, table=TABLE):
    """DELETE one row. Returns how many rows were deleted."""
    table = _table_name(table)
    cur = conn.cursor()
    cur.execute(f"DELETE FROM {table} WHERE rowid = ?", (row_id,))
    conn.commit()
    return cur.rowcount
