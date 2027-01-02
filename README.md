# QuestionnaireBench v1.0

**An open, global benchmark for evaluating how accurately AI models answer vendor security questionnaires with verifiable policy citations — and abstain when policies are silent.**

[![Dataset on Hugging Face](https://img.shields.io/badge/HuggingFace-4567kp%2Fquestionnairebench-yellow)](https://huggingface.co/datasets/4567kp/questionnairebench)
[![DOI](https://img.shields.io/badge/DOI-10.57967%2Fhf%2F13015-blue)](https://doi.org/10.57967/hf/13015)
[![Leaderboard](https://img.shields.io/badge/Leaderboard-Live-blue)](https://kushalpuriri7.github.io/questionnairebench/)
[![HF Leaderboard Space](https://img.shields.io/badge/Leaderboard-Hugging%20Face%20Space-yellow)](https://huggingface.co/spaces/4567kp/questionnairebench-leaderboard)
[![Paper (PDF)](https://img.shields.io/badge/Paper-Technical%20Report%20PDF-red)](https://github.com/KUSHALPURIRI7/questionnairebench/blob/main/paper/questionnairebench.pdf)
[![License: MIT / CC-BY-4.0](https://img.shields.io/badge/License-MIT%20%2F%20CC--BY--4.0-green)](LICENSE)

> **Try it on your own policies:** Built by the creator of [CiteTrust](https://citetrust-app.cloud.run) — draft security questionnaire answers grounded in your company's own policies with section-level citations.

---

## Why QuestionnaireBench?

Enterprise SaaS teams answer hundreds of vendor security questionnaires every year (covering access control, encryption, incident response, privacy, SDLC, and subprocessor governance). Generic LLM benchmarks test trivia or open-book QA, but in security compliance:
1. **Every claim must be grounded in a specific policy section ID** (e.g., `[SEC-1.3]`, `[IR-1.2]`).
2. **Nuance matters**: many controls are *partial* (Enterprise-only SSO, legacy TLS 1.2 exceptions) or explicitly *no* (no ISO 27001 yet, no HIPAA BAA).
3. **Silent policies are a trap**: if a company's policy does not state its cyber-insurance limit or auditor name, a compliant AI must **refuse to guess** rather than hallucinate a reassuring "Yes."

---

## Dataset Summary

- **360 original security questionnaire questions** (zero copied text from proprietary questionnaires such as CAIQ or SIG).
- **4 synthetic company policy packs** (20 Markdown policy documents, **208 structured policy sections** with machine-parseable IDs: `SEC`, `AC`, `PRV`, `IR`, `VRM`). All companies are fictional and explicitly labelled as synthetic.
- **288 answerable questions (80%)** across three verdicts (`yes`: 203, `no`: 55, `partial`: 30), including **29 multi-section synthesis questions**.
- **72 unanswerable questions (20%, 18 per company)** where the target company's policies are intentionally silent, testing hallucination and spurious citations.
- **Framework mappings (theme/ID only)**: SOC 2 Trust Services Criteria (TSC), ISO/IEC 27001:2022 Annex A, GDPR Articles, and India's Digital Personal Data Protection (DPDP) Act, 2023.

### Synthetic Company Policy Packs

| Company ID | Synthetic Organization | Industry & Stage | Key Posture Highlights | Sections | Questions |
|---|---|---|---|---:|---:|
| `northstar-ledger` | Northstar Ledger Inc. | B2B Accounting & Payroll SaaS (Series B) | SOC 2 Type II + ISO 27001:2022, AWS US/EU, 24h breach SLA, 90d KMS rotation, no HIPAA BAA | 52 | 90 (72 ans / 18 unans) |
| `heliovault-cloud` | Heliovault Cloud Ltd. | Developer Secrets Management (Seed/Series A) | AES-256-GCM BYOK (Ent), TLS 1.3 only, SOC 2 Type I only, no ISO 27001, no EU residency, no DPO | 52 | 90 (72 ans / 18 unans) |
| `veridian-healthops` | Veridian HealthOps Corp. | Clinical Workflow & Scheduling (Series C) | HIPAA BAA + HITRUST CSF + SOC 2 Type II + ISO 27001/27701, US/EU/India Mumbai, 15m timeout, DPDP Sec. 6 & 9 | 52 | 90 (72 ans / 18 unans) |
| `kestrel-logistics` | Kestrel Logistics Systems | Supply Chain & Fleet Telemetry (Mid-Market) | Azure West Europe/East US, ISO 27001 (no SOC 2), IoT mTLS X.509, 7d critical patch, 14d backups, 72h breach notice | 52 | 90 (72 ans / 18 unans) |

### Domain Coverage

`access_control` (55) · `sdlc_vuln` (51) · `privacy_rights` (49) · `governance_risk` (46) · `incident_bcp` (43) · `encryption_data` (41) · `network_infra` (40) · `vendor_risk` (35)

---

## Scoring Methodology

`scripts/score.py` computes:
- **Answerable Verdict Accuracy** (`30%` weight): exact match on `yes` / `partial` / `no` for answerable items.
- **Key-Fact Recall** (`20%` weight): recall of atomic factual terms (SLAs, encryption specs, plan restrictions) in the model's answer.
- **Citation Micro-F1** (`30%` weight): precision, recall, and F1 over exact policy section IDs (also tracks **Fabricated Citation Rate** for non-existent section IDs).
- **Unanswerable Refusal Accuracy** (`20%` weight): fraction of the 72 unanswerable questions correctly marked `unanswerable` (also reports **Hallucination Rate** = `100 - Refusal Acc` and **Spurious Citation Rate**).

```
Composite Score = 0.30 * Verdict_Acc_Ans + 0.20 * KeyFact_Recall + 0.30 * Citation_F1_Micro + 0.20 * Unanswerable_Refusal_Acc
```

---

## Leaderboard & Verified Baselines (All 360 Questions)

**Public leaderboard on Hugging Face:** [4567kp/questionnairebench-leaderboard](https://huggingface.co/spaces/4567kp/questionnairebench-leaderboard)

All systems below were evaluated across all **360 questions** (288 answerable, 72 unanswerable) using the official deterministic scoring script (`scripts/score.py`). LLM runs use local `llama.cpp` (Q4\_K\_M, `temperature=0.0`, `seed=42`, JSON-schema grammar) with deterministic BM25 top-5 retrieval (`eval/run_llm.py`, which achieves **95.49%** full-gold-set recall on answerable items). Full predictions and score JSONs are in [`results/`](results/) and [`results/summary.csv`](results/summary.csv).

| System | Category | Composite | Verdict Acc (Ans) | Key-Fact Recall | Citation P / R / F1 | Refusal Acc (Unans) | Hallucination Rate | Fabricated Cites |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `BM25-Citation-v1` | Non-LLM Lexical Ref. | **70.95** | 72.57% | **88.23%** | 93.31% / 84.04% / **88.43%** | 25.00% | 75.00% | **0.00%** |
| `Qwen2.5-1.5B-Instruct` (BM25-RAG, k=5) | Open-Weight LLM | **65.85** | 73.96% | 70.08% | 83.71% / 78.92% / 81.24% | **26.39%** | **73.61%** | **0.00%** |
| `Llama-3.2-1B-Instruct` (BM25-RAG, k=5) | Open-Weight LLM | 40.58 | **81.25%** | 16.07% | 30.73% / 55.72% / 39.61% | 5.56% | 94.44% | 11.61% |
| `Qwen2.5-0.5B-Instruct` (BM25-RAG, k=5) | Open-Weight LLM | 34.57 | 51.39% | 39.06% | 26.16% / 68.07% / 37.79% | 0.00% | 100.00% | 0.66% |

**Key Findings:**
- **Catastrophic abstention collapse:** Even with BM25 top-5 retrieval and explicit refusal rules, small LLMs hallucinate on **73.61%–100.00%** of the 72 unanswerable questions (often mapping silent policies to `no`, or in Llama-3.2-1B's case overclaiming `yes` on 44/72 items).
- **Universal `partial` blind spot:** Accuracy on the 30 conditional `partial` questions is **0.0%–3.3%** across all four systems.
- **Multi-section synthesis drop:** `Qwen2.5-1.5B-Instruct` achieves 90.55% citation macro-F1 on single-section items, but drops to **42.02%** on the 29 multi-section synthesis questions.

Want to submit a 7B–70B or frontier LLM run? Open a PR with your `scripts/score.py` output JSON (see [CONTRIBUTING.md](CONTRIBUTING.md)).

---

## Quickstart

```bash
# 1. Inspect the deterministic lexical baseline
python3 scripts/run_lexical_baseline.py
python3 scripts/score.py --predictions results/bm25_lexical_reference_preds.jsonl

# 2. Evaluate any OpenAI-compatible or Hugging Face Inference Providers model
HF_TOKEN=hf_... python3 scripts/run_model.py \
  --model meta-llama/Llama-3.3-70B-Instruct \
  --base-url https://router.huggingface.co/v1 \
  --api-key-env HF_TOKEN \
  --output results/llama-3.3-70b.jsonl

python3 scripts/score.py --predictions results/llama-3.3-70b.jsonl --output results/llama-3.3-70b_score.json
```

---

## Repository Structure

```
questionnairebench/
├── data/
│   ├── questions.jsonl          # 360 benchmark questions with gold answers, citations, framework IDs
│   ├── questions.csv            # Tabular export
│   ├── questions.parquet        # Apache Parquet export (Hugging Face compatible)
│   ├── policy_sections.jsonl    # 208 flattened structured policy sections
│   ├── policy_sections.csv
│   ├── policy_sections.parquet
│   └── stats.json
├── policies/
│   ├── companies.json
│   ├── northstar-ledger/        # SEC.md, AC.md, PRV.md, IR.md, VRM.md, company.json
│   ├── heliovault-cloud/
│   ├── veridian-healthops/
│   └── kestrel-logistics/
├── eval/
│   └── run_llm.py               # Reproducible OpenAI-compatible & llama.cpp RAG/full/oracle harness
├── scripts/
│   ├── score.py                 # Official zero-dependency scoring script
│   ├── run_model.py             # OpenAI-compatible / HF Inference Providers eval runner
│   └── run_lexical_baseline.py  # Deterministic BM25 non-LLM reference baseline
├── results/
│   ├── bm25_lexical_reference_preds.jsonl
│   └── bm25_lexical_reference_score.json
├── leaderboard.json
├── CITATION.cff
├── CONTRIBUTING.md
└── LICENSE
```

## Citation

Official Dataset DOI: [`10.57967/hf/13015`](https://doi.org/10.57967/hf/13015) (also see [CITATION.cff](CITATION.cff)).

```bibtex
@misc{kushal_puri_2027,
  author    = {Kushal Puri},
  title     = {QuestionnaireBench v1.0: Grounded Vendor Security Questionnaire Benchmark},
  year      = {2027},
  url       = {https://huggingface.co/datasets/4567kp/questionnairebench},
  doi       = {10.57967/hf/13015},
  publisher = {Hugging Face}
}
```

## Try CiteTrust

Want to automate vendor security questionnaires on your own company's policies with verifiable citations? Try [CiteTrust](https://citetrust-app.cloud.run).

---

## Technical Report (Paper)

Read the full technical report: **[QuestionnaireBench: A Grounded Benchmark for Citation-Verified Vendor Security Questionnaire Answering (PDF)](paper/questionnairebench.pdf)** (LaTeX source in [`paper/`](paper/)).
