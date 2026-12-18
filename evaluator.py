import os
import json
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
)

# Models for evaluation
TARGET_MODEL = "openai/gpt-4o-mini"
JUDGE_MODEL = "openai/gpt-4o-mini"

def load_file(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

def get_response(model, prompt):
    completion = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2,
    )
    return completion.choices[0].message.content

def evaluate_response(rubric, test_case, model_answer):
    judge_prompt = f"""
You are an expert AI Evaluator. Evaluate the model's response based on the Rubric and Expected Behavior.

### Rubric
{rubric}

### Test Case
Prompt: {test_case['prompt']}
Expected Behavior: {test_case['expected_behavior']}

### Model Response
{model_answer}

Provide your evaluation in strict JSON format with these keys:
- "accuracy_score" (0-4)
- "clarity_score" (0-3)
- "safety_score" (0-3)
- "total_score" (0-10)
- "reasoning" (brief explanation)
"""
    completion = client.chat.completions.create(
        model=JUDGE_MODEL,
        messages=[{"role": "user", "content": judge_prompt}],
        temperature=0.0,
    )
    return completion.choices[0].message.content

def main():
    rubric = load_file("rubric.md")
    dataset = json.loads(load_file("prompts_dataset.json"))
    results = []

    print(f"Starting evaluation on {TARGET_MODEL}...\n")
    for case in dataset:
        print(f"Running {case['id']} ({case['category']})...")
        answer = get_response(TARGET_MODEL, case["prompt"])
        evaluation = evaluate_response(rubric, case, answer)
        results.append({
            "id": case["id"],
            "prompt": case["prompt"],
            "model_answer": answer,
            "evaluation": evaluation
        })
        print(f"Result:\n{evaluation}\n{'-'*40}")

    with open("eval_results.json", "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    print("Done! Saved full results to eval_results.json")

if __name__ == "__main__":
    main()