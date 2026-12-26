import pandas as pd
import streamlit as st

from app_model.db import connect_database
from app_model.records import add_record, delete_record, get_all_records, get_columns, update_record
from app_model.session import require_login

require_login()
st.title("Manage the data")

dataset = st.selectbox("Dataset", ["IT", "Cybersecurity", "AI"])
table = {"IT": "it", "Cybersecurity": "cybersecurity", "AI": "ai"}[dataset]

conn = connect_database()
df = get_all_records(conn, table)
if df.empty:
    st.info("The database is empty. Run `python load_data.py` in the terminal first.")
    conn.close()
    st.stop()

columns = get_columns(conn, table)
is_number = {c: pd.api.types.is_numeric_dtype(df[c]) for c in columns}
add_tab, edit_tab, delete_tab = st.tabs(["Add a row", "Edit a value", "Delete a row"])

with add_tab:
    with st.form("add_row"):
        values = {}
        for column in columns:
            values[column] = st.number_input(column, value=0.0) if is_number[column] else st.text_input(column)
        if st.form_submit_button("Add row"):
            add_record(conn, values, table)
            st.success("Row added.")

with edit_tab:
    row_id = st.number_input("row_id", min_value=1, step=1)
    column = st.selectbox("Column to change", columns)
    new_value = st.number_input("New value", value=0.0) if is_number[column] else st.text_input("New value")
    if st.button("Save change"):
        if update_record(conn, int(row_id), column, new_value, table):
            st.success("Updated.")
        else:
            st.error("No row has that id.")

with delete_tab:
    row_id = st.number_input("row_id of the row to delete", min_value=1, step=1)
    sure = st.checkbox("Yes, delete it for good")
    if st.button("Delete row", disabled=not sure):
        if delete_record(conn, int(row_id), table):
            st.success("Deleted.")
        else:
            st.error("No row has that id.")

conn.close()
