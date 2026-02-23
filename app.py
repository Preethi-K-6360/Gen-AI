import os
import json

from dotenv import load_dotenv
import google.generativeai as genai
from flask import Flask, render_template, request, jsonify

# ─── Load environment variables ───────────────────────────────────────────────
load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if not GEMINI_API_KEY:
    raise EnvironmentError(
        "GEMINI_API_KEY is not set. Please add it to your .env file."
    )

# ─── Configure Gemini ─────────────────────────────────────────────────────────
genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-2.5-flash")

# ─── Flask App ────────────────────────────────────────────────────────────────
app = Flask(__name__)


@app.route("/")
def home():
    """Render the main budget analysis page."""
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    """
    Accepts JSON with income and a list of expense categories.
    Returns AI-generated budgeting advice as structured JSON.
    """
    try:
        data = request.get_json(force=True)

        income = data.get("income", "").strip()
        expenses = data.get("expenses", [])  # list of {category, amount}
        currency = data.get("currency", "INR")
        goals = data.get("goals", "").strip()

        # ── Input validation ──────────────────────────────────────────────────
        if not income:
            return jsonify({"error": "Income is required."}), 400
        try:
            income_val = float(income)
            if income_val <= 0:
                raise ValueError
        except ValueError:
            return jsonify({"error": "Income must be a positive number."}), 400

        if not expenses:
            return jsonify({"error": "Please add at least one expense."}), 400

        # ── Build expense summary text ────────────────────────────────────────
        expense_lines = "\n".join(
            f"  - {e['category']}: {currency} {e['amount']}"
            for e in expenses
            if e.get("category") and e.get("amount")
        )
        total_expenses = sum(
            float(e["amount"]) for e in expenses if e.get("amount")
        )
        savings = income_val - total_expenses

        goals_line = f"\nFinancial Goals: {goals}" if goals else ""

        # ── Gemini Prompt ─────────────────────────────────────────────────────
        prompt = f"""
You are PocketSmart AI, an expert personal finance advisor. Analyze the following monthly budget and provide actionable, friendly advice.

=== BUDGET SNAPSHOT ===
Monthly Income: {currency} {income_val:,.2f}
Total Expenses: {currency} {total_expenses:,.2f}
Net Savings:    {currency} {savings:,.2f} ({(savings/income_val*100):.1f}% of income)

Expense Breakdown:
{expense_lines}{goals_line}

=== YOUR TASK ===
Respond ONLY with a valid JSON object (no markdown, no code blocks) using exactly this structure:
{{
  "health_score": <integer 1-100 representing overall financial health>,
  "health_label": "<Poor | Fair | Good | Excellent>",
  "summary": "<2-3 sentence overall assessment in a warm, encouraging tone>",
  "insights": [
    {{"icon": "<emoji>", "title": "<short title>", "detail": "<actionable 1-2 sentence insight>"}},
    {{"icon": "<emoji>", "title": "<short title>", "detail": "<actionable 1-2 sentence insight>"}},
    {{"icon": "<emoji>", "title": "<short title>", "detail": "<actionable 1-2 sentence insight>"}}
  ],
  "saving_tips": [
    "<concrete saving tip 1>",
    "<concrete saving tip 2>",
    "<concrete saving tip 3>",
    "<concrete saving tip 4>"
  ],
  "budget_recommendation": {{
    "needs": <recommended % for needs like rent/food/utilities>,
    "wants": <recommended % for wants like dining out/entertainment>,
    "savings": <recommended % for savings/investments>
  }},
  "warning": "<null or a brief warning string if expenses exceed income or savings < 10%>"
}}

Be specific to the actual numbers provided. Keep language clear, practical, and motivating.
"""

        response = model.generate_content(prompt)
        raw_text = response.text.strip()

        # ── Strip markdown code fences if present ─────────────────────────────
        if raw_text.startswith("```"):
            raw_text = raw_text.split("```")[1]
            if raw_text.startswith("json"):
                raw_text = raw_text[4:]
        raw_text = raw_text.strip()

        result = json.loads(raw_text)

        # Attach computed values for the frontend
        result["computed"] = {
            "income": income_val,
            "total_expenses": total_expenses,
            "net_savings": savings,
            "savings_rate": round(savings / income_val * 100, 1),
            "currency": currency,
        }

        return jsonify(result)

    except json.JSONDecodeError:
        return jsonify({
            "error": "AI returned an unexpected format. Please try again.",
            "raw": raw_text if 'raw_text' in locals() else ""
        }), 500
    except Exception as e:
        return jsonify({"error": f"An error occurred: {str(e)}"}), 500


if __name__ == "__main__":
    app.run(debug=True, port=8000)
