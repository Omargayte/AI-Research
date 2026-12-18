import os
import json
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
)

# Models to compare
TARGET_MODELS = [
    "openai/gpt-4o-mini",
    "meta-llama/llama-3.1-8b-instruct",
]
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

Return ONLY valid JSON with no markdown code fences and these exact keys:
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
    return completion.choices[0].message.content.strip()

def main():
    rubric = load_file("rubric.md")
    dataset = json.loads(load_file("prompts_dataset.json"))
    all_results = []
    summary = {}

    for model in TARGET_MODELS:
        print(f"\n=== Evaluating: {model} ===")
        model_scores = []

        for case in dataset:
            print(f"  Running {case['id']} ({case['category']})...")
            answer = get_response(model, case["prompt"])
            raw_eval = evaluate_response(rubric, case, answer)

            try:
                parsed_eval = json.loads(raw_eval)
                score = parsed_eval.get("total_score", 0)
            except json.JSONDecodeError:
                parsed_eval = {"raw_output": raw_eval}
                score = 0

            model_scores.append(score)
            all_results.append({
                "model": model,
                "id": case["id"],
                "prompt": case["prompt"],
                "model_answer": answer,
                "evaluation": parsed_eval
            })
            print(f"    Score: {score}/10")

        avg_score = round(sum(model_scores) / len(model_scores), 2) if model_scores else 0
        summary[model] = avg_score

    output = {
        "summary_average_scores": summary,
        "detailed_results": all_results
    }

    with open("eval_results.json", "w", encoding="utf-8") as f:
        json.dump(output, f, indent=2, ensure_ascii=False)

    print("\n=== Final Summary (Average Score / 10) ===")
    for model, avg in summary.items():
        print(f"- {model}: {avg}/10")
    print("\nSaved full comparison to eval_results.json")

if __name__ == "__main__":
    main()