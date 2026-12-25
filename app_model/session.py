import streamlit as st


def init_session() -> None:
    st.session_state.setdefault("logged_in", False)
    st.session_state.setdefault("username", "")


def require_login() -> None:
    init_session()
    if not st.session_state.logged_in:
        st.warning("Please log in on the home page first.")
        st.stop()


def logout() -> None:
    st.session_state.logged_in = False
    st.session_state.username = ""