import streamlit as st

from app_model.db import connect_database
from app_model.records import get_all_records, get_columns, search_records
from app_model.session import require_login

st.set_page_config(page_title="Data", layout="wide")
require_login()

st.title("Records")

conn = connect_database()
try:
    columns = get_columns(conn)
    query = st.text_input("Search")
    col = st.selectbox("Column", columns) if columns else None
    df = search_records(conn, col, query.strip()) if (query.strip() and col) else get_all_records(conn)
finally:
    conn.close()

if not df.empty:
    sort_col = st.selectbox("Sort by", df.columns.tolist())
    ascending = st.checkbox("Ascending", value=True)
    df = df.sort_values(by=sort_col, ascending=ascending)

st.caption(f"{len(df)} row(s)")
st.dataframe(df, use_container_width=True)
