# Streamlit Data App

**A small Streamlit app for viewing and managing IT, cybersecurity, and AI sample data.**

[![Python](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/built%20with-Streamlit-ff4b4b.svg)](https://streamlit.io/)


---

## About

This app lets a user view and manage small datasets for IT, cybersecurity, and AI. Each field has a dashboard and a table view, and the Manage and Ask AI pages use a shared dataset selector.

The app currently starts with four example sample rows for each field.
## Features

- **Login** – register and sign in to view and manage datasets.
- **Dashboards** – group data, filter values, and view counts, averages, and charts.
- **View Data** – open the records in a table.
- **Manage** – add, edit, or delete records from a selected dataset.
- **Ask AI** – send a short summary of a selected dataset to an AI model.

## Tech Stack

| Area     | Tools                     |
| -------- | ------------------------- |
| Language | Python 3.11+              |
| Web app  | Streamlit                 |
| Database | SQLite                    |
| Security | bcrypt, Streamlit secrets |
| Data     | pandas, requests          |
| AI       | Groq by default           |

## Getting Started

Run these commands from the project folder (requires Python 3.11+):

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python load_data.py
streamlit run main.py
```

`load_data.py` creates the three field tables and inserts the example rows. Running it again resets those tables and the records in them.

### Configuration

Ask AI needs a provider key. Set `AI_API_KEY` in the environment or create `.streamlit/secrets.toml`:

```toml
AI_API_KEY = "your-groq-api-key"
```

The default provider is Groq. To use OpenAI, change `AI_PROVIDER` in `app_model/ai.py` and add an OpenAI key. Keep `secrets.toml` private by adding it to `.gitignore`.

## Usage

1. Register and log in.
2. Choose **IT**, **Cybersecurity**, or **AI** from the sidebar.
3. Use **Dashboard** or **View Data** on a field page.
4. Open **Manage** to add, edit, or delete a row.
5. Open **Ask AI**, choose a dataset, and ask a question. This action requires an API key.

## Project Structure

```text
CST1510-Week-12-/
├── main.py
├── pages/
│   ├── 0_Home.py
│   ├── 1_IT.py
│   ├── 2_Cybersecurity.py
│   ├── 3_AI.py
│   ├── 4_Manage.py
│   └── 5_Ask_AI.py
├── app_model/
│   ├── ai.py
│   ├── db.py
│   ├── records.py
│   ├── schema.py
│   ├── session.py
│   └── users.py
├── DATA/
│   ├── app.db              # created locally by the app
│   └── raw.csv             # fetched country data; not used by the current loader
├── .streamlit/
│   └── secrets.toml        # create locally for the AI key
├── .gitignore
├── fetch_data.py
├── load_data.py
├── requirements.txt
└── README.md
```

## Security

- Passwords are hashed with bcrypt and are not stored as plain text.
- SQL values use parameterised queries.
- Viewing pages require a logged-in session. 
- API keys can be set in the environment or Streamlit secrets. The secrets file and database are ignored by Git.

## Acknowledgements

- **Libraries:** [Streamlit](https://docs.streamlit.io/), [pandas](https://pandas.pydata.org/), [requests](https://requests.readthedocs.io/), [bcrypt](https://pypi.org/project/bcrypt/), and [OpenAI Python SDK](https://github.com/openai/openai-python).
