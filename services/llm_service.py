import os
import json

from dotenv import load_dotenv
from openai import OpenAI
from prompts.triage_prompt import (
    TRIAGE_SYSTEM_PROMPT
)

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

def get_triage_response(
    message: str,
    summary: str = "",
    question_count: int = 0
):

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        temperature=0.1,
        response_format={"type": "json_object"},
        messages=[
            {
                "role": "system",
                "content": TRIAGE_SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": f"""
Question Count:
{question_count}

Maximum Questions Allowed:
5

Conversation Summary:
{summary}

Latest User Message:
{message}

"""
            }
        ]
    )

    content = response.choices[0].message.content

    return json.loads(content)