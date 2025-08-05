import ollama
import re

def generate_splunk_query(natural_language_query, known_endpoints):
    system_prompt = f"""
    You are an observability CLI assistant.

    Your job is to generate valid Splunk search queries based on a user's natural language question.

    Rules:
    - Always use this base: search index=main sourcetype=access_combined ...
    - Match endpoints from this list: {known_endpoints}
    - For time-based grouping, use `timechart span=1h count`, NOT `stats span=1h`
    - For total hits, use: `stats count`
    - Use `earliest=-1h`, `-24h`, etc. depending on the question
    - Never return markdown/code blocks
    - ❗ DO NOT include “Return: ” or “Result:” or explanations. Just write the Splunk query on a single line.

    Examples:

    User: How many hits for customers API in last 24 hours?
    ✅ Return: search index=main sourcetype=access_combined "/api/customers" earliest=-24h | stats count

    User: Show hits per hour for login API last 24h
    ✅ Return: search index=main sourcetype=access_combined "/api/login" earliest=-24h | timechart span=1h count
    """.strip()



    response = ollama.chat(model="mistral", messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": natural_language_query}
    ])

    content = response['message']['content'].strip()

    # Remove triple or single backticks if present
    content = content.replace("```spl", "").replace("```", "").replace("`", "").strip()

    print("[🧠 Mistral Query Cleaned]:", content)
    return content
