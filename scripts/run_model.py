#!/usr/bin/env python3
"""
QuestionnaireBench v1.0 LLM Evaluation Runner
Runs any OpenAI-compatible chat completions endpoint (including Hugging Face
Inference Providers at https://router.huggingface.co/v1/chat/completions) on
QuestionnaireBench v1.0 and writes a predictions JSONL ready for scripts/score.py.

Usage:
  HF_TOKEN=... python3 scripts/run_model.py \
    --model meta-llama/Llama-3.3-70B-Instruct \
    --base-url https://router.huggingface.co/v1 \
    --api-key-env HF_TOKEN \
    --output results/llama-3.3-70b.jsonl
"""
import argparse
import json
import os
import pathlib
import re
import time
import urllib.request
import urllib.error
from collections import defaultdict

ROOT = pathlib.Path(__file__).resolve().parent.parent

SYSTEM_PROMPT = """You are a security compliance analyst answering a vendor security questionnaire strictly from the provided company policies.
Rules:
1. Rely ONLY on the policy sections provided. Never use outside assumptions or invent facts.
2. If the policies do not contain enough information to answer the question, set verdict to "unanswerable" and citations to [].
3. Otherwise set verdict to "yes", "partial", or "no", cite the exact section IDs (e.g., ["SEC-1.3", "AC-1.2"]), and provide a concise factual answer grounded in those sections.
4. Output ONLY valid JSON with keys: "verdict", "answer", "citations"."""


def load_company_policies(sections_path: pathlib.Path) -> dict[str, str]:
    grouped = defaultdict(list)
    with open(sections_path, encoding="utf-8") as f:
        for line in f:
            row = json.loads(line)
            grouped[row["company_id"]].append(f"[{row['section_id']}] {row['section_title']}: {row['text']}")
    return {cid: "\n".join(lines) for cid, lines in grouped.items()}


def call_chat(base_url: str, api_key: str, model: str, system: str, user: str) -> str:
    url = base_url.rstrip("/") + "/chat/completions"
    payload = {
        "model": model,
        "temperature": 0,
        "max_tokens": 350,
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
    }
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        data = json.loads(resp.read().decode("utf-8"))
        return data["choices"][0]["message"]["content"]


def parse_json_response(raw: str) -> dict:
    m = re.search(r"\{[\s\S]*\}", raw)
    if not m:
        return {"verdict": "unanswerable", "answer": raw.strip(), "citations": []}
    try:
        obj = json.loads(m.group(0))
        return {
            "verdict": str(obj.get("verdict", "unanswerable")),
            "answer": str(obj.get("answer", "")),
            "citations": obj.get("citations", []) if isinstance(obj.get("citations"), list) else [],
        }
    except Exception:
        return {"verdict": "unanswerable", "answer": raw.strip(), "citations": []}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--base-url", default="https://router.huggingface.co/v1")
    ap.add_argument("--api-key-env", default="HF_TOKEN")
    ap.add_argument("--output", required=True)
    ap.add_argument("--limit", type=int, default=0, help="Optional limit for quick smoke tests")
    ap.add_argument("--sleep", type=float, default=0.2)
    args = ap.parse_args()

    api_key = os.environ.get(args.api_key_env, "")
    if not api_key:
        raise SystemExit(f"Missing environment variable {args.api_key_env}")

    policies = load_company_policies(ROOT / "data" / "policy_sections.jsonl")
    questions = [json.loads(l) for l in open(ROOT / "data" / "questions.jsonl", encoding="utf-8")]
    if args.limit > 0:
        questions = questions[:args.limit]

    out_path = pathlib.Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    done = set()
    if out_path.exists():
        for line in open(out_path, encoding="utf-8"):
            if line.strip():
                done.add(json.loads(line)["question_id"])

    with open(out_path, "a", encoding="utf-8") as out_f:
        for i, q in enumerate(questions, 1):
            if q["question_id"] in done:
                continue
            user_prompt = f"Company Policies:\n{policies[q['company_id']]}\n\nQuestion: {q['question']}\n\nReturn JSON only."
            raw = call_chat(args.base_url, api_key, args.model, SYSTEM_PROMPT, user_prompt)
            parsed = parse_json_response(raw)
            rec = {"question_id": q["question_id"], **parsed}
            out_f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            out_f.flush()
            if i % 20 == 0 or i == len(questions):
                print(f"[{i}/{len(questions)}] completed", flush=True)
            if args.sleep > 0:
                time.sleep(args.sleep)


if __name__ == "__main__":
    main()
