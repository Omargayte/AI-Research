# AI Research: LLM Evaluation & Rubric Framework

A lightweight Python framework for evaluating Large Language Model (LLM) responses using an LLM-as-a-Judge approach via OpenRouter.

## Features
- **Automated Test Execution:** Runs structured test prompts from `prompts_dataset.json` against a target model.
- **Rubric-Based Scoring:** Evaluates accuracy, clarity, and safety/alignment based on criteria defined in `rubric.md`.
- **Structured JSON Output:** Saves model responses, scores, and detailed reasoning to `eval_results.json`.

## Setup
1. Install dependencies:
   ```bash
   pip install -r requirements.txt