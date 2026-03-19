import os
from dotenv import load_dotenv

from agents.competitor import get_competitor, get_response
from agents.judge import get_judge, judge_response

load_dotenv()

LLM_A = os.getenv("LLM_A")
LLM_B = os.getenv("LLM_B")
JUDGE_LLM = os.getenv("JUDGE_LLM")

# Initialize models
llm_a = get_competitor(LLM_A)
llm_b = get_competitor(LLM_B)
judge_llm = get_judge(JUDGE_LLM)

# Test prompts
test_prompts = [
    "Explain AWS IAM in simple terms",
    "Difference between Security Group and NACL",
    "What is Docker and why is it used",
    "Explain CI/CD for a beginner",
    "What is Kubernetes in simple words"
]

score_a = 0
score_b = 0

for prompt in test_prompts:
    print("=" * 50)
    print(f"QUESTION: {prompt}")

    # Step 1: get responses
    answer_a = get_response(
    llm_a,
    f"Explain in detail with examples and technical depth: {prompt}"
    )

    answer_b = get_response(
    llm_b,
    f"Explain in very simple terms for a beginner, keep it short: {prompt}"
    )

    # Step 2: judge
    result = judge_response(judge_llm, prompt, answer_a, answer_b)

    print(f"Winner: {result['winner']}")
    print(f"Reason: {result['reason']}")

    if result["winner"] == "A":
        score_a += 1
    elif result["winner"] == "B":
        score_b += 1

# Final result
print("=" * 50)
print("FINAL SCORES")
print(f"LLM A: {score_a}")
print(f"LLM B: {score_b}")

if score_a > score_b:
    print("🏆 Winner: LLM A")
elif score_b > score_a:
    print("🏆 Winner: LLM B")
else:
    print("🤝 It's a Tie")