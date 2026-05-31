# ⚕ MIRA — Medical Intelligence Robotic Automation

A health prediction application built with Python and Streamlit that uses the **Anthropic Claude API** to generate AI-powered health risk assessments from patient blood test results.

---

## Features

- **Full CRUD** — Create, Read, Update, and Delete patient records
- **AI Health Prediction** — Calls the Claude API to generate a clinical risk assessment from Glucose, Haemoglobin, and Cholesterol values
- **Input Validation** — Validates email format, date of birth, and numeric blood test values
- **Dashboard** — Summary KPIs (average glucose, haemoglobin, cholesterol) plus a full patient table
- **Persistent Storage** — SQLite database (`patients.db`)
- **Professional UI** — Dark clinical theme with a responsive layout

---

## Tech Stack

| Layer | Technology | Reason |
|-------|-----------|--------|
| Frontend | Streamlit | Rapid, Python-native UI with minimal boilerplate |
| Backend | Python 3.10+ | Clean, readable, widely used in ML/AI pipelines |
| Database | SQLite | Zero-config persistent storage, ideal for local/prototype apps |
| AI API | Anthropic Claude (`claude-sonnet-4-20250514`) | State-of-the-art reasoning for clinical text generation |

---

## Setup & Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/mira-health-app.git
cd mira-health-app
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure your API key

Create a `.env` file in the project root:

```
ANTHROPIC_API_KEY=your_api_key_here
```

Get a free API key at [console.anthropic.com](https://console.anthropic.com).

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
├── predictor.py     # Anthropic Claude API integration
├── patients.db      # SQLite database (auto-created on first run)
├── requirements.txt # Python dependencies
├── .env             # API key (NOT committed to Git)
└── README.md
```

---

## AI Integration

`predictor.py` sends the patient's blood values to the Claude API with a structured clinical prompt:

```python
client.messages.create(
    model="claude-sonnet-4-20250514",
    max_tokens=300,
    messages=[{"role": "user", "content": prompt}]
)
```

The model returns a 2–3 sentence risk assessment covering potential indicators for diabetes, anaemia, or cardiovascular risk.

---

## Challenges

- **AI response consistency** — Medical prompts needed to be precise to avoid vague outputs. Solved by including reference ranges directly in the prompt.
- **SQLite thread safety** — Streamlit runs multiple threads; resolved with `check_same_thread=False`.
- **Edit pre-population** — Loading existing date values into Streamlit's `date_input` required explicit `datetime.strptime` conversion.

---

## Security

- API keys are stored in `.env` and loaded via `python-dotenv`
- `.env` and `patients.db` are excluded from Git via `.gitignore`

---

## License

MIT"# mira-health-app" 
