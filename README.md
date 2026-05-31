# ⚕ MIRA — Medical Intelligence Robotic Automation

A health prediction application built with Python and Streamlit that uses a **Random Forest ML model** to generate health risk assessments from patient blood test results.

---

## Features

- **Full CRUD** — Create, Read, Update, and Delete patient records
- **Search Patient** — Search records by name or email address
- **ML Health Prediction** — Uses a scikit-learn Random Forest classifier to predict health risk from Glucose, Haemoglobin, and Cholesterol values
- **Input Validation** — Validates email format, date of birth, and numeric blood test values
- **Dashboard** — Summary KPIs (total patients, average glucose, haemoglobin, cholesterol) plus a full patient table
- **Persistent Storage** — SQLite database (`patients.db`)
- **Clean UI** — Simple, responsive Streamlit interface

---

## Tech Stack

| Layer | Technology | Reason |
|-------|-----------|--------|
| Frontend | Streamlit | Rapid, Python-native UI with minimal boilerplate |
| Backend | Python 3.10+ | Clean, readable, widely used in ML/AI pipelines |
| Database | SQLite | Zero-config persistent storage, ideal for local/prototype apps |
| ML Model | scikit-learn Random Forest | Lightweight, interpretable, runs fully offline with no API key required |

---

## ML Model

The prediction model is a **Random Forest classifier** trained on synthetic clinical data based on standard medical reference ranges:

| Condition | Criteria |
|-----------|----------|
| Normal | Glucose 70–99, Haemoglobin 12–17.5, Cholesterol <200 |
| Diabetes Risk | Glucose > 126 |
| Anaemia Risk | Haemoglobin < 12 |
| Cardiovascular Risk | Cholesterol > 240 |
| Multiple Risks | Combination of the above |

The model is trained at application startup and requires no external API or internet connection.

---

## Setup & Installation

### 1. Clone the repository

```bash
git clone https://github.com/kirubia/mira-health-app.git
cd mira-health-app
```

### 2. Create a virtual environment

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the app

```bash
streamlit run app.py
```

Visit `http://localhost:8501` in your browser.

---

## Project Structure

```
mira-health-app/
├── app.py           # Main Streamlit application (UI + routing)
├── database.py      # SQLite CRUD operations
├── predictor.py     # Random Forest ML model and prediction logic
├── patients.db      # SQLite database (auto-created on first run)
├── requirements.txt # Python dependencies
└── README.md
```

---

## Challenges

- **External API limitations** — External AI APIs either had quota limits or were blocked on the network, so a local ML model using scikit-learn was implemented instead, which runs fully offline.
- **SQLite thread safety** — Streamlit runs multiple threads; resolved with `check_same_thread=False`.
- **Edit pre-population** — Loading existing date values into Streamlit's `date_input` required explicit `datetime.strptime` conversion.

---

## Security

- No API keys or sensitive configuration values are committed to this repository
- `patients.db` is excluded from Git via `.gitignore`

---

## License

MIT
