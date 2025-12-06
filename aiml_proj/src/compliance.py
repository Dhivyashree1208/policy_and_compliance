import google.generativeai as genai
import json

genai.configure(api_key="AIzaSyA0PFsw7s0euN4iBEq3sIHqB0Vner-oVg8")

model = genai.GenerativeModel("gemini-2.5-flash")



def evaluate_compliance(user_clause, top_rules):
    """
    Generic compliance evaluator using Gemini AI.
    Works for ANY rulebook without manual logic.
    """

    if not top_rules:
        return {
            "status": "Unclear",
            "reason": "No relevant policy rule was retrieved.",
            "suggested_clause": None,
            "matched_rule": None,
        }

    best = top_rules[0]
    rule_text = best["rule"]["text"]
    similarity = best["similarity"]

    prompt = f"""
You are an expert Contract Compliance AI.

Compare the following:

POLICY RULE:
\"\"\"{rule_text}\"\"\"

CLAUSE:
\"\"\"{user_clause}\"\"\"

Evaluate whether the clause complies with the policy rule strictly based on meaning.

Return output in **valid JSON ONLY** with keys:
- "status": "Compliant", "Non-Compliant", or "Unclear"
- "reason": Explain briefly based only on the texts
- "suggested_clause": Rewrite the clause to be compliant (if needed)

Example JSON format:
{{
  "status": "Non-Compliant",
  "reason": "...",
  "suggested_clause": "..."
}}

Return JSON ONLY.
"""

    response = model.generate_content(prompt)
    text = response.text.strip()

   
    try:
        result = json.loads(text)
    except:
        result = {
            "status": "Unclear",
            "reason": "AI output not parseable.",
            "suggested_clause": None
        }

    result["matched_rule"] = best
    result["similarity"] = similarity

    return result
