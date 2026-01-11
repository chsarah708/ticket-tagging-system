# ticket_tagger.py
# Module for tagging support tickets using Llama 3

import json
import re
import requests
from difflib import get_close_matches
from config import VALID_TAGS, TAGS_LIST

# --- Prompt template ---
PROMPT_TEMPLATE = """
You are an expert support ticket classifier. Classify the following ticket into the most relevant categories from the allowed list below.

Allowed tags: {tags}

Rules:
- Output ONLY a JSON object with key "tags".
- Include exactly 3 tags, ranked from most to least relevant.
- Use ONLY tags from the allowed list. Do NOT invent new tags.

Examples:

Ticket: "I can't log in after changing my password."
{{"tags": ["Login Issue", "Password Reset", "Bug Report"]}}

Ticket: "I was charged twice for my monthly plan."
{{"tags": ["Billing", "Subscription Cancellation", "Email Notification"]}}

Now classify this ticket:

Ticket: "{ticket}"
"""

# --- Function to call Llama 3 via Ollama ---
def ask_llama3(ticket: str) -> str:
    prompt = PROMPT_TEMPLATE.format(
        tags=json.dumps(TAGS_LIST),
        ticket=ticket
    )
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama2:7b",
            "prompt": prompt,
            "stream": False,
            "options": {"temperature": 0.1}  # lower = more predictable
        }
    )
    if response.ok:
        return response.json()["response"]
    else:
        raise Exception("Failed to call Llama 3")

# --- Validate and clean tags ---
def clean_tags(llm_output: str, top_k: int = 3):
    # Try to parse JSON
    try:
        match = re.search(r"\{.*\}", llm_output, re.DOTALL)
        data = json.loads(match.group())
        raw_tags = data.get("tags", [])
    except:
        # Fallback: extract quoted strings
        raw_tags = re.findall(r'"([^"]+)"', llm_output)

    # Keep exact matches
    valid = [t for t in raw_tags if t in VALID_TAGS]

    # Fix typos with fuzzy matching
    if len(valid) < top_k:
        for bad_tag in raw_tags:
            if bad_tag not in VALID_TAGS:
                close = get_close_matches(bad_tag, VALID_TAGS, n=1, cutoff=0.6)
                if close and close[0] not in valid:
                    valid.append(close[0])

    # Final fallback (should rarely happen)
    if not valid:
        valid = TAGS_LIST[:top_k]

    return valid[:top_k]

# --- Main function ---
def auto_tag_ticket(ticket: str):
    print(f"📝 Ticket: {ticket}")
    raw_response = ask_llama3(ticket)
    print(f"🤖 Raw LLM output: {raw_response.strip()}")
    final_tags = clean_tags(raw_response)
    print(f"✅ Final tags: {final_tags}\n")
    return final_tags