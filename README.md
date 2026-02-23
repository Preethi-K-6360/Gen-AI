# 💰 PocketSmart AI — Budget & Recommendation Assistant

> Google Cloud Generative AI project powered by **Gemini 1.5 Flash** · Flask · Python

---

## 📁 Project Structure

```
smartpocket/
│
├── .gitignore              ← Excludes .env and cache files
├── .env.example            ← Template — copy to .env
├── requirements.txt        ← Python dependencies
├── README.md               ← This file
├── app.py                  ← Flask backend (routes + Gemini API calls)
│
├── templates/
│   └── index.html          ← Main UI (Jinja2 template)
│
└── static/
    └── styles.css          ← All styling (dark editorial theme)
```

**Note:** `.env` is **not tracked in git** — create it locally by copying `.env.example`

---

## 🚀 Setup & Run

### Prerequisites
- Python 3.8 or higher
- A Google Gemini API key (free at [aistudio.google.com](https://aistudio.google.com/app/apikey))

---

### Step 1 — Clone or download the project

```bash
git clone <your-repo-url>
cd smartpocket
```

### Step 2 — Create a virtual environment

```bash
python -m venv venv

# Activate it:
source venv/bin/activate        # macOS / Linux
venv\Scripts\activate           # Windows
```

### Step 3 — Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4 — Add your Gemini API key

```bash
cp .env.example .env
```

Open `.env` and replace the placeholder:

```
GEMINI_API_KEY=AIzaSy...your_actual_key_here
```

> ⚠️ Never hardcode the key in your Python files. The key is loaded securely via `python-dotenv`.

### Step 5 — Run the app

```bash
python app.py
```

Visit **[http://localhost:5000](http://localhost:5000)** in your browser.

---

## 🔌 API Reference

### `GET /`
Renders the main budget analysis page.

### `POST /analyze`
Accepts a JSON body and returns AI-generated budget advice.

**Request Body:**
```json
{
  "income": "75000",
  "currency": "INR",
  "expenses": [
    { "category": "Rent", "amount": "20000" },
    { "category": "Food", "amount": "8000" },
    { "category": "Transport", "amount": "3000" }
  ],
  "goals": "Save for a home down payment"
}
```

**Success Response (200):**
```json
{
  "health_score": 72,
  "health_label": "Good",
  "summary": "You're managing your finances well...",
  "insights": [
    { "icon": "📈", "title": "Savings Rate", "detail": "Your 29% savings rate is above the recommended 20%." }
  ],
  "saving_tips": ["Cancel unused subscriptions", "..."],
  "budget_recommendation": { "needs": 50, "wants": 30, "savings": 20 },
  "warning": null,
  "computed": {
    "income": 75000,
    "total_expenses": 53000,
    "net_savings": 22000,
    "savings_rate": 29.3,
    "currency": "INR"
  }
}
```

**Error Response (400/500):**
```json
{ "error": "Description of what went wrong." }
```

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 🧠 AI Analysis | Gemini 1.5 Flash analyzes your complete budget picture |
| 📊 Health Score | 1–100 financial wellness score with animated ring |
| 💡 Key Insights | 3 targeted, personalized observations |
| 💰 Saving Tips | 4 concrete, actionable saving recommendations |
| 📉 Budget Split | Recommended needs/wants/savings allocation |
| ⚠️ Warnings | Auto-detects overspending or dangerously low savings |
| 🎯 Goal Tracking | Align recommendations to your stated financial goals |
| 📱 Responsive | Works on desktop and mobile |

---

## 🔒 Security Notes

- API key is **never hardcoded** — always loaded from `.env` via `python-dotenv`
- `.gitignore` excludes `.env` from version control
- In production, use environment variables from your hosting platform (Heroku, GCP, Railway, etc.) instead of `.env`

---

## 🛠 Tech Stack

| Layer | Tech |
|-------|------|
| AI Model | Google Gemini 1.5 Flash |
| Backend  | Python 3 · Flask 3 |
| Frontend | HTML5 · CSS3 · Vanilla JS |
| Config   | python-dotenv |
| Fonts    | Syne + Epilogue (Google Fonts) |
