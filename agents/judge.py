from langchain_google_genai import ChatGoogleGenerativeAI
from utils.prompts import JUDGE_PROMPT
import json
import re


def get_judge(model_name):
    return ChatGoogleGenerativeAI(
        model=model_name,
        temperature=0
    )


def judge_response(judge_llm, question, answer_a, answer_b):
    prompt = JUDGE_PROMPT.format(
        question=question,
        answer_a=answer_a,
        answer_b=answer_b
    )

    # Force strict JSON output
    prompt += "\n\nReturn ONLY valid JSON. No explanation."

    response = judge_llm.invoke(prompt)

    # ✅ FIX: handle list or string response
    if isinstance(response.content, list):
        response_text = " ".join([str(x) for x in response.content])
    else:
        response_text = str(response.content)

    response_text = response_text.strip()

    # Try direct parse
    try:
        return json.loads(response_text)
    except:
        pass

    # Extract JSON
    try:
        match = re.search(r"\{.*\}", response_text, re.DOTALL)
        if match:
            return json.loads(match.group())
    except:
        pass

    return {
        "winner": "tie",
        "reason": "Parsing error"
    }