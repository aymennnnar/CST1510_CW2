import streamlit as st

from app_model.db import connect_database
from app_model.schema import create_user_table
from app_model.session import init_session, logout
from app_model.users import login_user, register_user

st.set_page_config(page_title="CST1510_CW2", layout="wide")
init_session()

st.title("CST1510_CW2 Web App")

if st.session_state.logged_in:
    st.success(f"Logged in as **{st.session_state.username}**.")
    st.write("Use the sidebar to open **1_Data**, **2_Dashboard**, or **3_Manage**.")
    if st.button("Log out"):
        logout()
        st.rerun()
    st.stop()

tab_login, tab_register = st.tabs(["Log in", "Register"])

with tab_login:
    with st.form("login_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        submitted = st.form_submit_button("Log in")

    if submitted:
        conn = connect_database()
        try:
            create_user_table(conn)
            ok, msg = login_user(conn, username, password)
        finally:
            conn.close()

        if ok:
            st.session_state.logged_in = True
            st.session_state.username = username.strip()
            st.rerun()
        else:
            st.error(msg)

with tab_register:
    with st.form("register_form"):
        new_username = st.text_input("Username")
        new_password = st.text_input("Password", type="password")
        reg_submitted = st.form_submit_button("Register")

    if reg_submitted:
        conn = connect_database()
        try:
            create_user_table(conn)
            ok, msg = register_user(conn, new_username, new_password)
        finally:
            conn.close()

        if ok:
            st.success(msg)
        else:
            st.error(msg)