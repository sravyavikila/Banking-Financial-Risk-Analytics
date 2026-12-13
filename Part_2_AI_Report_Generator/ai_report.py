import re
import requests
import json

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "qwen2.5:3b"


def ask_ollama(prompt):
    """Send a prompt to the local Ollama model."""

    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL_NAME,
                "prompt": prompt,
                "stream": False,
                "options": {
                    "temperature": 0.1,
                    "num_predict": 1000
                }
            },
            timeout=180
        )

        response.raise_for_status()

        result = response.json()

        return result.get(
            "response",
            "AI did not return a response."
        )

    except requests.exceptions.ConnectionError:
        return (
            "Ollama is not running. "
            "Please start Ollama and try again."
        )

    except requests.exceptions.Timeout:
        return "AI request timed out. Please try again."

    except Exception as e:
        return f"AI Error: {str(e)}"


def format_context(context):
    """Convert Python-calculated data into readable JSON."""

    return json.dumps(
        context,
        indent=2,
        ensure_ascii=False,
        default=str
    )


def generate_executive_summary(context):
    """Generate a safe qualitative executive summary."""

    prompt = """
You are a banking management analyst.

Write a qualitative executive summary based on the
supplied financial context.

Do not include:
- Numbers or numerical values
- Currency amounts
- Percentages
- Specific branch names
- Unsupported financial claims

Cover:
1. Overall portfolio observations
2. Repayment monitoring
3. Risk management priorities
4. Management recommendations
5. Data limitations

Do not invent facts or causes.
Do not claim fraud or predict defaults.
Clearly label recommendations as suggestions.
"""

    financial_data = json.dumps(
        context,
        indent=2,
        ensure_ascii=False,
        default=str
    )

    result = ask_ollama(
        prompt + "\nFinancial Context:\n" + financial_data
    )

    # Reject AI output containing numerical claims.
    if re.search(
        r"\d|₹|RMB|USD|INR|percent|percentage",
        result,
        re.IGNORECASE
    ):
        return """
Executive Summary

1. Overall Portfolio Observation

The portfolio includes multiple loan categories and branches.
Management should monitor portfolio performance regularly.

2. Repayment Monitoring

Regular monitoring of repayment patterns and outstanding
loans is recommended.

3. Risk Management Priorities

Loans requiring additional review should be examined
using the bank's established risk assessment process.

4. Management Recommendations

- Strengthen repayment monitoring.
- Review loans requiring additional attention.
- Improve branch-level reporting.
- Conduct regular portfolio risk assessments.

5. Data Limitations

The available dataset has limitations. Further borrower
and economic information may be required for deeper analysis.

Note: Refer to the Python KPI Dashboard for all
official financial figures.
"""

    return result


def answer_manager_question(question, context):
    """
    Answer management questions using calculated data.
    """

    financial_data = format_context(context)

    prompt = f"""
You are a banking financial analysis assistant.

Answer the manager's question using ONLY
the Python-calculated business information below.

STRICT RULES:

1. Use only supplied figures.
2. Currency is Indian Rupees (INR / ₹).
3. Never use RMB or any other currency.
4. Never invent numbers or facts.
5. Never add or remove zeros.
6. Do not calculate unsupported percentages.
7. Do not guess missing information.
8. If information is insufficient, say so clearly.
9. Do not claim fraud or predict defaults.
10. Do not make loan approval or rejection decisions.
11. Explain which supplied figures support your answer.

PYTHON-CALCULATED BUSINESS CONTEXT:

{financial_data}

MANAGER'S QUESTION:

{question}

Provide a clear professional answer.
"""

    return ask_ollama(prompt)

def explain_insights(observations, context):
    """
    Generate short AI explanations for Python-calculated insights.
    """

    observation_data = format_context(observations)

    prompt = f"""
You are a banking management analyst.

Explain the following five Python-calculated observations.

For each observation:
1. Explain why it matters to management.
2. Give one practical recommendation.
3. Mention one limitation requiring human review.

STRICT RULES:
- Use only the supplied observations.
- Never invent or change financial figures.
- Use Indian Rupees (₹).
- Do not claim fraud or predict defaults.
- Label recommendations as suggestions.
- Do not make loan approval decisions.
- Keep each explanation short and clear.

PYTHON-CALCULATED OBSERVATIONS:
{observation_data}
"""

    return ask_ollama(prompt)


