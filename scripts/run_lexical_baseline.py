#!/usr/bin/env python3
"""
Deterministic Non-LLM Lexical Reference Baseline (BM25-Citation-v1)
for QuestionnaireBench v1.0.

This is NOT an LLM. It provides a transparent, zero-cost, reproducible lexical
retrieval lower bound so researchers can verify the scoring pipeline and compare
LLMs against pure BM25 policy-section matching.
"""
import json
import math
import pathlib
import re
from collections import Counter, defaultdict

ROOT = pathlib.Path(__file__).resolve().parent.parent
STOP = {
    "a", "an", "and", "are", "as", "at", "be", "by", "can", "do", "does", "for",
    "from", "has", "have", "how", "in", "is", "it", "its", "of", "on", "or",
    "that", "the", "their", "they", "this", "to", "under", "was", "what", "when",
    "where", "which", "who", "will", "with", "you", "your", "any", "all",
}


def tokenize(text: str) -> list[str]:
    return [t for t in re.findall(r"[a-z0-9][a-z0-9\-\.]*", text.lower()) if len(t) > 1 and t not in STOP]


def build_bm25(sections: list[dict]):
    docs = [tokenize(s["section_title"] + " " + s["text"]) for s in sections]
    N = len(docs)
    avgdl = sum(len(d) for d in docs) / max(N, 1)
    df = Counter()
    for d in docs:
        for tok in set(d):
            df[tok] += 1

    def score_query(q: str) -> list[tuple[float, dict]]:
        q_toks = tokenize(q)
        scored = []
        k1, b = 1.5, 0.75
        for s, d in zip(sections, docs):
            tf = Counter(d)
            dl = len(d)
            sc = 0.0
            for t in q_toks:
                if t not in tf:
                    continue
                idf = math.log((N - df[t] + 0.5) / (df[t] + 0.5) + 1.0)
                num = tf[t] * (k1 + 1.0)
                den = tf[t] + k1 * (1.0 - b + b * dl / avgdl)
                sc += idf * (num / den)
            scored.append((sc, s))
        scored.sort(key=lambda x: x[0], reverse=True)
        return scored

    return score_query


def main():
    by_company = defaultdict(list)
    with open(ROOT / "data" / "policy_sections.jsonl", encoding="utf-8") as f:
        for line in f:
            row = json.loads(line)
            by_company[row["company_id"]].append(row)

    retrievers = {cid: build_bm25(secs) for cid, secs in by_company.items()}

    out_dir = ROOT / "results"
    out_dir.mkdir(parents=True, exist_ok=True)
    pred_path = out_dir / "bm25_lexical_reference_preds.jsonl"

    preds = []
    with open(ROOT / "data" / "questions.jsonl", encoding="utf-8") as f:
        for line in f:
            q = json.loads(line)
            ranked = retrievers[q["company_id"]](q["question"])
            top_score, top_sec = ranked[0]
            # Threshold calibrated conservatively on BM25 score
            if top_score < 6.5:
                preds.append({
                    "question_id": q["question_id"],
                    "verdict": "unanswerable",
                    "answer": "Not answerable from the provided policies (BM25 retrieval score below threshold).",
                    "citations": [],
                })
            else:
                cites = [top_sec["section_id"]]
                if len(ranked) > 1 and ranked[1][0] >= 0.72 * top_score and ranked[1][0] >= 6.5:
                    cites.append(ranked[1][1]["section_id"])
                txt_l = top_sec["text"].lower()
                if any(neg in txt_l for neg in ["does not ", "is not ", "prohibited", "never ", "no physical"]):
                    verdict = "no"
                else:
                    verdict = "yes"
                preds.append({
                    "question_id": q["question_id"],
                    "verdict": verdict,
                    "answer": top_sec["text"],
                    "citations": cites,
                })

    with open(pred_path, "w", encoding="utf-8") as f:
        for p in preds:
            f.write(json.dumps(p, ensure_ascii=False) + "\n")
    print(f"Wrote {len(preds)} predictions to {pred_path}")


if __name__ == "__main__":
    main()
