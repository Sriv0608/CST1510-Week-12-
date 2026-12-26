from contextlib import closing

import streamlit as st

from app_model.db import connect_database
from app_model.schema import create_user_table
from app_model.session import init_session, log_in, log_out
from app_model.users import get_user, login_user, register_user

st.set_page_config(page_title="CST1510 Data App", layout="wide")
init_session()


def render_login():
    st.title("CST1510 Data App")
    with closing(connect_database()) as conn:
        login_tab, register_tab = st.tabs(["Log in", "Register"])

        with login_tab:
            with st.form("login_form"):
                username = st.text_input("Username")
                password = st.text_input("Password", type="password")
                submitted = st.form_submit_button("Log in")
            if submitted:
                ok, message = login_user(conn, username, password)
                if ok:
                    user = get_user(conn, username.strip())
                    log_in(user[1], user[3])
                    st.rerun()
                else:
                    st.error(message)

        with register_tab:
            with st.form("register_form"):
                new_name = st.text_input("Choose a username")
                new_password = st.text_input(
                    "Choose a password (8+ characters)", type="password"
                )
                confirm = st.text_input("Confirm password", type="password")
                registered = st.form_submit_button("Register")
            if registered:
                if new_password != confirm:
                    st.error("The two passwords do not match.")
                else:
                    ok, message = register_user(conn, new_name, new_password)
                    if ok:
                        st.success(message)
                    else:
                        st.error(message)


with closing(connect_database()) as conn:
    create_user_table(conn)

st.markdown(
    """<style>
    [data-testid="stSidebarNav"] a[aria-current="page"] {background:#fff!important}
    [data-testid="stSidebarNav"] a[aria-current="page"] * {
        color:#111!important;font-weight:600!important
    }
    </style>""",
    unsafe_allow_html=True,
)

if st.session_state["logged_in"]:
    pages = [
        st.Page("pages/0_Home.py", title="Home"),
        st.Page("pages/1_IT.py", title="IT", default=True),
        st.Page("pages/2_Cybersecurity.py", title="Cybersecurity"),
        st.Page("pages/3_AI.py", title="AI"),
        st.Page("pages/4_Manage.py", title="Manage"),
        st.Page("pages/5_Ask_AI.py", title="Ask AI"),
    ]
    page = st.navigation(pages, position="sidebar")
    if st.sidebar.button("Log out"):
        log_out()
        st.rerun()
    page.run()
else:
    login = st.Page(render_login, title="Log in", default=True)
    st.navigation([login], position="hidden").run()