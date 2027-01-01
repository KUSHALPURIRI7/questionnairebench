#!/usr/bin/env python3
"""
QuestionnaireBench v1.0 Reproducible LLM Evaluation Harness (eval/run_llm.py)

Evaluates any OpenAI-compatible chat completions endpoint (including local
llama.cpp llama-server, Ollama, vLLM, or hosted APIs) on QuestionnaireBench v1.0
under three controlled context regimes:
  - rag    : BM25 top-k retrieved policy sections per question (default k=5)
  - full   : Full company policy pack (all 52 sections, grouped by company for KV prefix caching)
  - oracle : Diagnostic upper bound (gold sections + BM25 distractors up to k for answerable;
             BM25 top-k distractors for unanswerable)

Outputs:
  - Predictions JSONL compatible with scripts/score.py
  - Optional official score JSON (--score-output)

Example (local llama-server):
  llama-server -m models/qwen2.5-1.5b-instruct-q4_k_m.gguf --port 8080 -c 8192 -t 8
  python3 eval/run_llm.py \
    --model qwen2.5-1.5b-instruct-q4_k_m \
    --base-url http://127.0.0.1:8080/v1 \
    --mode rag --top-k 5 --json-schema --cache-prompt \
    --output results/qwen2.5_1.5b_rag_preds.jsonl \
    --score-output results/qwen2.5_1.5b_rag_score.json
"""
from __future__ import annotations

import argparse
import concurrent.futures
import json
import math
import os
import pathlib
import re
import sys
import time
import urllib.error
import urllib.request
from collections import Counter, defaultdict

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

SYSTEM_INSTRUCTIONS = """You are a strict security compliance analyst answering a vendor security questionnaire ONLY from the provided company policy excerpts.
Rules:
1. Rely EXCLUSIVELY on the policy sections provided below. Never invent facts, numbers, certifications, or policies not explicitly stated.
2. If the provided policy sections do NOT contain enough information to answer the question, you MUST set "verdict" to "unanswerable", "citations" to [], and briefly explain that the policies do not specify this.
3. If the policies answer the question:
   - Set "verdict" to "yes" (fully supported/implemented), "partial" (conditionally supported, limited to certain plans/scopes, or with explicit exceptions), or "no" (explicitly not supported, prohibited, or absent).
   - Cite ONLY the exact section IDs from the provided excerpts (e.g., ["AC-1.1", "SEC-1.3"]) that support your answer.
   - Write a concise, factual "answer" preserving concrete numbers, timeframes, standards, and exceptions from those sections.
4. Respond ONLY with a valid JSON object containing keys: "verdict", "answer", "citations"."""

RESPONSE_JSON_SCHEMA = {
    "type": "json_schema",
    "json_schema": {
        "name": "questionnaire_response",
        "strict": True,
        "schema": {
            "type": "object",
            "properties": {
                "verdict": {
                    "type": "string",
                    "enum": ["yes", "partial", "no", "unanswerable"],
                },
                "answer": {"type": "string"},
                "citations": {
                    "type": "array",
                    "items": {"type": "string"},
                },
            },
            "required": ["verdict", "answer", "citations"],
            "additionalProperties": False,
        },
    },
}

STOPWORDS = {
    "a", "an", "the", "is", "are", "was", "were", "be", "been", "being",
    "do", "does", "did", "have", "has", "had", "to", "of", "in", "on",
    "for", "with", "at", "by", "from", "as", "or", "and", "if", "your",
    "you", "organization", "company", "how", "what", "when", "where",
    "which", "who", "any", "all", "can", "will", "that", "this", "it",
    "its", "their", "they", "them", "we", "our",
}


def tokenize(text: str) -> list[str]:
    return [t for t in re.findall(r"[a-z0-9]+", text.lower()) if len(t) > 1 and t not in STOPWORDS]


class CompanyBM25:
    def __init__(self, sections: list[dict], k1: float = 1.5, b: float = 0.75):
        self.sections = sections
        self.by_id = {s["section_id"].upper(): s for s in sections}
        self.k1 = k1
        self.b = b
        self.docs = [tokenize(f"{s['section_title']} {s['text']}") for s in sections]
        self.avgdl = sum(len(d) for d in self.docs) / max(len(self.docs), 1)
        df = Counter()
        for d in self.docs:
            for term in set(d):
                df[term] += 1
        n = len(self.docs)
        self.idf = {t: math.log((n - c + 0.5) / (c + 0.5) + 1.0) for t, c in df.items()}

    def rank(self, query: str, top_k: int = 5) -> list[dict]:
        q_terms = tokenize(query)
        scored = []
        for idx, doc in enumerate(self.docs):
            tf = Counter(doc)
            dl = len(doc)
            score = 0.0
            for t in q_terms:
                if t not in tf:
                    continue
                f = tf[t]
                score += self.idf.get(t, 0.0) * (f * (self.k1 + 1.0)) / (
                    f + self.k1 * (1.0 - self.b + self.b * dl / max(self.avgdl, 1.0))
                )
            scored.append((score, idx))
        scored.sort(key=lambda x: (-x[0], x[1]))
        return [self.sections[idx] for _, idx in scored[:top_k]]


def format_section(s: dict) -> str:
    return f"[{s['section_id']}] {s['section_title']}: {s['text']}"


def build_messages(
    q: dict,
    mode: str,
    bm25: CompanyBM25,
    full_policy_text: str,
    top_k: int,
) -> list[dict]:
    if mode == "full":
        system_msg = (
            f"{SYSTEM_INSTRUCTIONS}\n\n"
            f"=== COMPANY POLICY PACK ({q['company_id']}) ===\n"
            f"{full_policy_text}"
        )
        user_msg = f"Question: {q['question']}\n\nReturn JSON only."
        return [
            {"role": "system", "content": system_msg},
            {"role": "user", "content": user_msg},
        ]

    if mode == "rag":
        selected = bm25.rank(q["question"], top_k=top_k)
    elif mode == "oracle":
        ranked = bm25.rank(q["question"], top_k=max(top_k + 4, 10))
        if q.get("answerable"):
            gold_ids = [c.upper() for c in q.get("gold_citations", [])]
            selected = [bm25.by_id[cid] for cid in gold_ids if cid in bm25.by_id]
            seen = {s["section_id"].upper() for s in selected}
            for s in ranked:
                if len(selected) >= top_k:
                    break
                if s["section_id"].upper() not in seen:
                    selected.append(s)
                    seen.add(s["section_id"].upper())
            # Deterministic order by section_id so gold is not always first
            selected.sort(key=lambda s: s["section_id"])
        else:
            selected = ranked[:top_k]
    else:
        raise ValueError(f"Unknown mode: {mode}")

    excerpts = "\n".join(format_section(s) for s in selected)
    user_msg = (
        f"Company Policy Excerpts ({q['company_id']}):\n"
        f"{excerpts}\n\n"
        f"Question: {q['question']}\n\n"
        f"Return JSON only."
    )
    return [
        {"role": "system", "content": SYSTEM_INSTRUCTIONS},
        {"role": "user", "content": user_msg},
    ]


def call_chat(
    base_url: str,
    api_key: str,
    model: str,
    messages: list[dict],
    max_tokens: int,
    use_json_schema: bool,
    cache_prompt: bool,
    timeout: int,
) -> tuple[str, dict]:
    url = base_url.rstrip("/") + "/chat/completions"
    payload: dict = {
        "model": model,
        "temperature": 0.0,
        "seed": 42,
        "max_tokens": max_tokens,
        "messages": messages,
    }
    if use_json_schema:
        payload["response_format"] = RESPONSE_JSON_SCHEMA
    if cache_prompt:
        payload["cache_prompt"] = True

    headers = {"Content-Type": "application/json"}
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"

    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers=headers,
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        data = json.loads(resp.read().decode("utf-8"))
        content = data["choices"][0]["message"]["content"]
        usage = data.get("usage", {})
        return content, usage


def parse_json_response(raw: str) -> dict:
    raw = (raw or "").strip()
    m = re.search(r"\{[\s\S]*\}", raw)
    if not m:
        return {"verdict": "unanswerable", "answer": raw, "citations": []}
    try:
        obj = json.loads(m.group(0))
        cites = obj.get("citations", [])
        if isinstance(cites, str):
            cites = [c.strip() for c in cites.split(",") if c.strip()]
        elif not isinstance(cites, list):
            cites = []
        return {
            "verdict": str(obj.get("verdict", "unanswerable")).strip().lower(),
            "answer": str(obj.get("answer", "")).strip(),
            "citations": [str(c).strip() for c in cites if str(c).strip()],
        }
    except Exception:
        return {"verdict": "unanswerable", "answer": raw, "citations": []}


def main():
    ap = argparse.ArgumentParser(description="Run an LLM on QuestionnaireBench v1.0")
    ap.add_argument("--model", required=True, help="Model name sent to OpenAI-compatible API")
    ap.add_argument("--base-url", default="http://127.0.0.1:8080/v1")
    ap.add_argument("--api-key-env", default="", help="Optional env var name for Bearer token")
    ap.add_argument("--mode", choices=["rag", "full", "oracle"], default="rag")
    ap.add_argument("--top-k", type=int, default=5, help="Sections retrieved in rag/oracle mode")
    ap.add_argument("--max-tokens", type=int, default=220)
    ap.add_argument("--json-schema", action="store_true", help="Enforce structured JSON schema response_format")
    ap.add_argument("--cache-prompt", action="store_true", help="Pass cache_prompt=true (llama-server)")
    ap.add_argument("--workers", type=int, default=1, help="Concurrent HTTP requests")
    ap.add_argument("--timeout", type=int, default=180)
    ap.add_argument("--limit", type=int, default=0, help="Optional question limit for smoke testing")
    ap.add_argument("--output", required=True, help="Predictions JSONL path")
    ap.add_argument("--score-output", default="", help="Optional score JSON path")
    args = ap.parse_args()

    api_key = os.environ.get(args.api_key_env, "") if args.api_key_env else ""

    sections_by_company: dict[str, list[dict]] = defaultdict(list)
    with open(ROOT / "data" / "policy_sections.jsonl", encoding="utf-8") as f:
        for line in f:
            row = json.loads(line)
            sections_by_company[row["company_id"]].append(row)

    bm25_by_company = {cid: CompanyBM25(secs) for cid, secs in sections_by_company.items()}
    full_text_by_company = {
        cid: "\n".join(format_section(s) for s in secs)
        for cid, secs in sections_by_company.items()
    }

    questions = [json.loads(l) for l in open(ROOT / "data" / "questions.jsonl", encoding="utf-8")]
    # Group by company_id so KV prefix caching in full mode hits on 89/90 questions per company
    questions.sort(key=lambda q: (q["company_id"], q["question_id"]))
    if args.limit > 0:
        questions = questions[: args.limit]

    out_path = pathlib.Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    done = set()
    if out_path.exists():
        for line in open(out_path, encoding="utf-8"):
            if line.strip():
                done.add(json.loads(line)["question_id"])

    todo = [q for q in questions if q["question_id"] not in done]
    print(
        f"Model={args.model} mode={args.mode} top_k={args.top_k} "
        f"total={len(questions)} done={len(done)} remaining={len(todo)}",
        flush=True,
    )

    t0 = time.time()
    completed = 0
    total_prompt_tok = 0
    total_comp_tok = 0

    def process_one(q: dict) -> tuple[dict, dict]:
        msgs = build_messages(
            q,
            args.mode,
            bm25_by_company[q["company_id"]],
            full_text_by_company[q["company_id"]],
            args.top_k,
        )
        for attempt in range(3):
            try:
                raw, usage = call_chat(
                    args.base_url,
                    api_key,
                    args.model,
                    msgs,
                    args.max_tokens,
                    args.json_schema,
                    args.cache_prompt,
                    args.timeout,
                )
                parsed = parse_json_response(raw)
                rec = {"question_id": q["question_id"], **parsed}
                return rec, usage
            except Exception as e:
                if attempt == 2:
                    raise
                time.sleep(1.5 * (attempt + 1))
        raise RuntimeError("Unreachable")

    with open(out_path, "a", encoding="utf-8") as out_f:
        if args.workers <= 1:
            for q in todo:
                rec, usage = process_one(q)
                out_f.write(json.dumps(rec, ensure_ascii=False) + "\n")
                out_f.flush()
                completed += 1
                total_prompt_tok += int(usage.get("prompt_tokens", 0))
                total_comp_tok += int(usage.get("completion_tokens", 0))
                if completed % 20 == 0 or completed == len(todo):
                    dt = time.time() - t0
                    rate = completed / max(dt, 1e-6)
                    eta = (len(todo) - completed) / max(rate, 1e-6)
                    print(
                        f"[{completed}/{len(todo)}] {dt:.1f}s elapsed ({rate:.2f} q/s, ETA {eta:.0f}s) "
                        f"ptok={total_prompt_tok} ctok={total_comp_tok}",
                        flush=True,
                    )
        else:
            with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as ex:
                futs = [ex.submit(process_one, q) for q in todo]
                for fut in concurrent.futures.as_completed(futs):
                    rec, usage = fut.result()
                    out_f.write(json.dumps(rec, ensure_ascii=False) + "\n")
                    out_f.flush()
                    completed += 1
                    total_prompt_tok += int(usage.get("prompt_tokens", 0))
                    total_comp_tok += int(usage.get("completion_tokens", 0))
                    if completed % 20 == 0 or completed == len(todo):
                        dt = time.time() - t0
                        rate = completed / max(dt, 1e-6)
                        eta = (len(todo) - completed) / max(rate, 1e-6)
                        print(
                            f"[{completed}/{len(todo)}] {dt:.1f}s elapsed ({rate:.2f} q/s, ETA {eta:.0f}s)",
                            flush=True,
                        )

    dt = time.time() - t0
    print(f"Finished {completed} questions in {dt:.1f}s.", flush=True)

    if args.score_output:
        import score as qb_score

        res = qb_score.score_predictions(
            ROOT / "data" / "questions.jsonl",
            ROOT / "data" / "policy_sections.jsonl",
            out_path,
        )
        res["run_metadata"] = {
            "model": args.model,
            "mode": args.mode,
            "top_k": args.top_k if args.mode != "full" else None,
            "json_schema": args.json_schema,
            "elapsed_seconds": round(dt, 2),
        }
        s_path = pathlib.Path(args.score_output)
        s_path.parent.mkdir(parents=True, exist_ok=True)
        s_path.write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")
        print("SCORES:", json.dumps(res["metrics"], indent=2), flush=True)


if __name__ == "__main__":
    main()
