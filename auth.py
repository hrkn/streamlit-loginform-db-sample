import logging
import sqlite3

import streamlit as st
import streamlit_authenticator as stauth
import yaml

logging.basicConfig(level=logging.DEBUG)
LOGGER = logging.getLogger(__name__)


def dict_factory(cursor, row):
    fields = [column[0] for column in cursor.description]
    return {key: value for key, value in zip(fields, row)}


def credentials_from_db() -> None:
    with sqlite3.connect("./auth.db") as con:
        con.row_factory = dict_factory
        credentials = {}
        for row in con.execute("SELECT * from users;"):
            credentials[row["user_id"]] = {
                "email": row["email"],
                "failed_login_attempts": row["failed_login_attempts"],
                "first_name": row["first_name"],
                "last_name": row["last_name"],
                "loggged_in": row["logged_in"],
                "password": row["password"],
                "roles": row["roles"].split(","),
            }
        return credentials


def on_login(kwargs) -> None:
    LOGGER.info(f"Login attempt: {kwargs}")


def authenticate() -> None:
    with open("./auth.yaml") as file:
        config = yaml.load(file, Loader=yaml.loader.SafeLoader)
    config["credentials"] = {"usernames": credentials_from_db()}

    authenticator = stauth.Authenticate(
        config["credentials"],
        config["cookie"]["name"],
        config["cookie"]["key"],
        config["cookie"]["expiry_days"],
    )
    LOGGER.info(f"session_state={st.session_state}")
    authenticator.login(callback=on_login)
    if st.session_state["authentication_status"]:
        ## ログイン成功
        with st.sidebar:
            st.markdown(f"## Welcome *{st.session_state['name']}*")
            authenticator.logout("Logout", "sidebar")
            st.divider()
        st.write("# Logged in!")

    elif st.session_state["authentication_status"] is False:
        st.error("Username/password is incorrect")

    elif st.session_state["authentication_status"] is None:
        st.warning("Please enter your username and password")
