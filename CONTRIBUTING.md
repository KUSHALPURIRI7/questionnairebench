# Contributing to QuestionnaireBench

We welcome model evaluation submissions, additional synthetic company policy packs, and scoring improvements.

## Submitting Model Results to the Leaderboard

1. Run your model on `data/questions.jsonl` using `scripts/run_model.py` (or your own harness) so it outputs a JSONL file with keys `question_id`, `verdict`, `answer`, and `citations`.
2. Score your predictions using the official script:
   ```bash
   python3 scripts/score.py \
     --predictions results/your_model_preds.jsonl \
     --output results/your_model_score.json
   ```
3. Open a pull request adding:
   - `results/your_model_score.json` (required)
   - `results/your_model_preds.jsonl` (strongly encouraged for reproducibility)
   - An entry in `leaderboard.json` with model name, provider/open-weights flag, inference date, and exact output metrics from `scripts/score.py`.

## Rules for Submissions

- Models must only see the target company's policy pack under `policies/<company_id>/` (or `data/policy_sections.jsonl` filtered to that `company_id`).
- Do not fine-tune or prompt-leak gold answers from `data/questions.jsonl`.
- Report exact, reproducible scores from `scripts/score.py`.
