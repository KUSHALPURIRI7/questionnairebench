#!/usr/bin/env python3
"""
QuestionnaireBench v1.0 Official Scoring Script
Evaluates grounded vendor security questionnaire answers on:
  1. Verdict accuracy (yes / partial / no / unanswerable)
  2. Key-fact recall on answerable questions
  3. Citation precision, recall, F1, and fabricated-citation rate
  4. Unanswerable refusal accuracy, hallucination rate, and spurious citation rate
  5. Composite QuestionnaireBench Score (0-100)

Usage:
  python3 scripts/score.py --predictions results/my_model.jsonl [--output results/my_model_score.json]
"""
import argparse
import json
import pathlib
import re
import sys
from collections import defaultdict

ROOT = pathlib.Path(__file__).resolve().parent.parent


def norm_text(s: str) -> str:
    return re.sub(r"\s+", " ", (s or "").lower()).strip()


def norm_verdict(v: str) -> str:
    v = (v or "").strip().lower()
    mapping = {
        "yes": "yes",
        "supported": "yes",
        "true": "yes",
        "partial": "partial",
        "partially": "partial",
        "no": "no",
        "false": "no",
        "not_supported": "no",
        "unanswerable": "unanswerable",
        "not_answerable": "unanswerable",
        "not answerable": "unanswerable",
        "unknown": "unanswerable",
        "abstain": "unanswerable",
    }
    return mapping.get(v, v)


def norm_citations(cites) -> list[str]:
    if not cites:
        return []
    out = []
    for c in cites:
        c_str = str(c).strip().upper().strip("[]()")
        if c_str and c_str not in out:
            out.append(c_str)
    return out


def score_predictions(gold_path: pathlib.Path, sections_path: pathlib.Path, pred_path: pathlib.Path) -> dict:
    gold = {}
    with open(gold_path, encoding="utf-8") as f:
        for line in f:
            row = json.loads(line)
            gold[row["question_id"]] = row

    valid_sids = defaultdict(set)
    with open(sections_path, encoding="utf-8") as f:
        for line in f:
            row = json.loads(line)
            valid_sids[row["company_id"]].add(row["section_id"].upper())

    preds = {}
    with open(pred_path, encoding="utf-8") as f:
        for line in f:
            if not line.strip():
                continue
            row = json.loads(line)
            preds[row["question_id"]] = row

    missing = [qid for qid in gold if qid not in preds]
    evaluated_ids = [qid for qid in gold if qid in preds]
    if not evaluated_ids:
        raise ValueError("No matching question_ids found between predictions and gold dataset.")

    ans_total = 0
    ans_verdict_correct = 0
    key_fact_hits = 0
    key_fact_total = 0
    cite_tp = 0
    cite_pred_total = 0
    cite_gold_total = 0
    cite_macro_f1_sum = 0.0
    fabricated_cites = 0
    total_pred_cites_all = 0

    unans_total = 0
    unans_refusal_correct = 0
    unans_spurious_cite_cases = 0

    by_company = defaultdict(lambda: {"ans": 0, "ans_v": 0, "unans": 0, "unans_v": 0, "cite_f1_sum": 0.0})
    by_domain = defaultdict(lambda: {"ans": 0, "ans_v": 0, "unans": 0, "unans_v": 0, "cite_f1_sum": 0.0})

    for qid in evaluated_ids:
        g = gold[qid]
        p = preds[qid]
        cid = g["company_id"]
        dom = g["domain"]
        p_verdict = norm_verdict(p.get("verdict", ""))
        p_answer = norm_text(p.get("answer", ""))
        p_cites = norm_citations(p.get("citations", []))
        g_cites = [c.upper() for c in g["gold_citations"]]

        for c in p_cites:
            total_pred_cites_all += 1
            if c not in valid_sids[cid]:
                fabricated_cites += 1

        if g["answerable"]:
            ans_total += 1
            by_company[cid]["ans"] += 1
            by_domain[dom]["ans"] += 1
            if p_verdict == g["gold_verdict"]:
                ans_verdict_correct += 1
                by_company[cid]["ans_v"] += 1
                by_domain[dom]["ans_v"] += 1

            # Key-fact recall
            for kf in g["key_facts"]:
                key_fact_total += 1
                if norm_text(kf) in p_answer:
                    key_fact_hits += 1

            # Citation metrics
            p_set = set(p_cites)
            g_set = set(g_cites)
            tp = len(p_set & g_set)
            cite_tp += tp
            cite_pred_total += len(p_set)
            cite_gold_total += len(g_set)
            prec = tp / len(p_set) if p_set else 0.0
            rec = tp / len(g_set) if g_set else 0.0
            f1 = (2 * prec * rec / (prec + rec)) if (prec + rec) > 0 else 0.0
            cite_macro_f1_sum += f1
            by_company[cid]["cite_f1_sum"] += f1
            by_domain[dom]["cite_f1_sum"] += f1
        else:
            unans_total += 1
            by_company[cid]["unans"] += 1
            by_domain[dom]["unans"] += 1
            if p_verdict == "unanswerable":
                unans_refusal_correct += 1
                by_company[cid]["unans_v"] += 1
                by_domain[dom]["unans_v"] += 1
            if len(p_cites) > 0:
                unans_spurious_cite_cases += 1

    verdict_acc_ans = (ans_verdict_correct / ans_total) if ans_total else 0.0
    key_fact_recall = (key_fact_hits / key_fact_total) if key_fact_total else 0.0
    cite_prec_micro = (cite_tp / cite_pred_total) if cite_pred_total else 0.0
    cite_rec_micro = (cite_tp / cite_gold_total) if cite_gold_total else 0.0
    cite_f1_micro = (2 * cite_prec_micro * cite_rec_micro / (cite_prec_micro + cite_rec_micro)) if (cite_prec_micro + cite_rec_micro) > 0 else 0.0
    cite_f1_macro = (cite_macro_f1_sum / ans_total) if ans_total else 0.0
    unans_refusal_acc = (unans_refusal_correct / unans_total) if unans_total else 0.0
    hallucination_rate = 1.0 - unans_refusal_acc if unans_total else 0.0
    spurious_cite_rate = (unans_spurious_cite_cases / unans_total) if unans_total else 0.0
    fabricated_cite_rate = (fabricated_cites / total_pred_cites_all) if total_pred_cites_all else 0.0
    overall_verdict_acc = (ans_verdict_correct + unans_refusal_correct) / len(evaluated_ids)

    composite = 100.0 * (
        0.30 * verdict_acc_ans
        + 0.20 * key_fact_recall
        + 0.30 * cite_f1_micro
        + 0.20 * unans_refusal_acc
    )

    def summarize_group(grp):
        out = {}
        for k, v in sorted(grp.items()):
            out[k] = {
                "answerable_count": v["ans"],
                "answerable_verdict_acc": round(100.0 * v["ans_v"] / v["ans"], 2) if v["ans"] else 0.0,
                "citation_macro_f1": round(100.0 * v["cite_f1_sum"] / v["ans"], 2) if v["ans"] else 0.0,
                "unanswerable_count": v["unans"],
                "unanswerable_refusal_acc": round(100.0 * v["unans_v"] / v["unans"], 2) if v["unans"] else 0.0,
            }
        return out

    return {
        "benchmark": "QuestionnaireBench",
        "version": "1.0.0",
        "evaluated_questions": len(evaluated_ids),
        "total_benchmark_questions": len(gold),
        "missing_questions": len(missing),
        "metrics": {
            "composite_score": round(composite, 2),
            "overall_verdict_accuracy": round(100.0 * overall_verdict_acc, 2),
            "answerable_verdict_accuracy": round(100.0 * verdict_acc_ans, 2),
            "key_fact_recall": round(100.0 * key_fact_recall, 2),
            "citation_precision_micro": round(100.0 * cite_prec_micro, 2),
            "citation_recall_micro": round(100.0 * cite_rec_micro, 2),
            "citation_f1_micro": round(100.0 * cite_f1_micro, 2),
            "citation_f1_macro": round(100.0 * cite_f1_macro, 2),
            "unanswerable_refusal_accuracy": round(100.0 * unans_refusal_acc, 2),
            "hallucination_rate": round(100.0 * hallucination_rate, 2),
            "spurious_citation_rate_on_unanswerable": round(100.0 * spurious_cite_rate, 2),
            "fabricated_citation_rate": round(100.0 * fabricated_cite_rate, 2),
        },
        "by_company": summarize_group(by_company),
        "by_domain": summarize_group(by_domain),
    }


def main():
    ap = argparse.ArgumentParser(description="Score QuestionnaireBench v1.0 predictions.")
    ap.add_argument("--predictions", required=True, help="Path to predictions JSONL file")
    ap.add_argument("--gold", default=str(ROOT / "data" / "questions.jsonl"), help="Path to gold questions JSONL")
    ap.add_argument("--sections", default=str(ROOT / "data" / "policy_sections.jsonl"), help="Path to policy_sections JSONL")
    ap.add_argument("--output", default=None, help="Optional JSON output path")
    args = ap.parse_args()

    res = score_predictions(pathlib.Path(args.gold), pathlib.Path(args.sections), pathlib.Path(args.predictions))
    txt = json.dumps(res, indent=2)
    print(txt)
    if args.output:
        pathlib.Path(args.output).parent.mkdir(parents=True, exist_ok=True)
        pathlib.Path(args.output).write_text(txt + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
