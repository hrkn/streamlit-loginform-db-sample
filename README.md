# Streamlit-Authenticate sample with DB

## What is this?

Sample implementation of authentication on Streamlit with [Streamlit-Authenticator](https://github.com/mkhorasani/Streamlit-Authenticator) using SQLite DB as credential store.

This idea was inspired from [Streamlit-Authenticator Issue #193](https://github.com/mkhorasani/Streamlit-Authenticator/issues/193).

<!--
## View in Streamlit Community Cloud

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](http://.streamlit.app/)
-->

## Installation and run at local

Prerequisites:
* git
* uv

1. Clone repository

1. Setup venv

   ```sh
   uv sync
   ```

1. Init DB (sqlite)

   Plain password of sample account below is `EY1KelRoSBuSFw`

   ```sql
   CREATE TABLE users (
     user_id                VARCHAR(50) PRIMARY KEY,
     email                  VARCHAR(100),
     failed_login_attempts  INTEGER,
     first_name             VARCHAR(20),
     last_name              VARCHAR(20),
     logged_in              INTEGER,
     password               VARCHAR(100),
     roles                  VARCHAR(50)
   );

   INSERT INTO users VALUES (
     'admin',
     'admin@example.com',
     0,
     'John',
     'Doe',
     0,
     '$2a$12$48Y7pq.0LJqyRTLjZZEcve2peLVFd5V4YVAy31Km2JHiZbC7PXlsK',
     'admin,editor,viewer'
   );
   ```

1. Run streamlit

   ```sh
   uv run streamlit run app.py
   ```
