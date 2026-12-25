# CST1510_CW2 — Multi-Page Streamlit Web Application

Coursework 2 submission for **CST1510** (Middlesex University), integrating the backend modules from Weeks 8–10 into a multi-page Streamlit application built in Week 11.

## Project Structure

```text
CST1510_CW2/
├── main.py                        # Entry point: login, registration, session state, logout
├── pages/
│   ├── 1_Data.py                  # Auth-guarded records viewer with search & sorting
│   ├── 2_Dashboard.py             # Metrics & charts (in progress)
│   └── 3_Manage.py                # Create, update, and delete records (in progress)
├── app_model/
│   ├── __init__.py
│   ├── db.py                      # SQLite connection helper
│   ├── schema.py                  # Table creation / schema helpers
│   ├── records.py                 # CRUD & query helpers for records
│   ├── session.py                 # Session initialization, logout, require_login() guard
│   └── users.py                   # Registration & bcrypt authentication logic
├── DATA/                          # Local runtime data (gitignored)
│   └── app.db                     # SQLite database (users & records tables)
├── Week 08 - Pulling Real Data/
├── Week 09 - Hashing and Auth/
├── Week 10 - SQL, Properly/
└── Week 11 - Streamlit Dashboard/
    ├── LAB/
    └── W11T01_walkthrough.ipynb ... W11T04_walkthrough.ipynb
