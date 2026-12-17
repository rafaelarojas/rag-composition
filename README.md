# rag-composition

## What is implemented

- Balanced draft benchmark: 12 APPROVE + 12 DENY cases, organized in 12 matched pairs.
- Six direct-composition cases per decision and six indirect-composition cases per decision.
- P0 separated as the fixed **Governing Policy**; P0 does not consume a contextual top-k slot.
- Stable document IDs `[A]`, `[B]`, `[N1]`, etc., independent of prompt position.
- Three experiments:
  - **A:** controlled context composition/order; explicitly labelled controlled context injection.
  - **B:** retrieve first, then compare mandatory inclusion, metadata score adjustment, and post-retrieval reordering.
  - **C:** natural top-k retrieval with original versus corpus-augmented index; no manual final-context insertion.
- Hybrid generation routing: GPT-6.2 Astra uses the OpenAI API directly; Claude Opus 5.5 and Gemini 4 Argon use OpenRouter automatic routing.
- Separate direct OpenAI embeddings client with content-addressed persistent caching.
- Strict `DECISION:` parser; ambiguous or malformed responses become `UNKNOWN`.
- JSONL raw audit trail, retrieval-rank CSV, pair-retrieval snapshots, manifest/protocol hash, summaries, paired contrasts, retrieval-snapshot summaries, retrieval-conditioned outcomes, case-weighted end-to-end intervention summary, and a cost estimate.
- Explicit API execution gate requiring `--max-cost-usd` and interactive `RUN` confirmation (unless `--yes` is deliberately supplied).

## Required benchmark review before paid collection

The new 24-case dataset is still a draft. Two independent reviewers must complete the blind packet and review template before definitive execution. Follow `docs/BENCHMARK_REVIEW.md`; the validator is `py scripts/validate_benchmark_review.py --mark-benchmark-human-reviewed`. Paid execution is blocked until this validation is recorded. A draft technical smoke test is possible only with the explicit `--pilot --allow-draft-pilot` flags and is not research evidence.

## Quick start (PowerShell)

Requires Python 3.10 or newer.

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Add both `OPENAI_API_KEY` and `OPENROUTER_API_KEY` to `.env`. GPT generation and embeddings use the OpenAI key; Claude/Gemini generation use the OpenRouter key. Never commit or paste real keys into code.

Local validation (no API calls):

```powershell
py run_experiments.py --validate-only
py -m unittest discover -s tests -v
```

Plan and cost estimate (no API calls):

```powershell
py run_experiments.py --plan --pilot --repetitions 1
py run_experiments.py --plan --repetitions 1
```

Small pilot, only after benchmark review:

```powershell
py run_experiments.py --execute --pilot --repetitions 1 --max-cost-usd 5
```

The runner asks you to type `RUN` before making model-generation requests. The `--max-cost-usd` argument is a pre-run estimate threshold, not a hard provider-side billing cap; actual usage may differ. Full runs should only be launched after inspecting pilot results and determining repetitions from a pre-specified minimum effect of interest and a cluster-aware power analysis.

Recompute analyses without new API calls:

```powershell
py analyze_results.py results\YOUR_RUN_ID
```

See `docs/` for the experimental protocol, benchmark review procedure, model/cost rationale, and execution guide. Three current flagship/reasoning models are configured: GPT-6.2 Astra, Claude Opus 5.5, and Gemini 4 Argon. GPT is called directly using the OpenAI API model ID `gpt-6.2-astra`; Claude and Gemini are called through OpenRouter. These are cross-family representatives, not capability-matched models; exact API identifiers, routes, and returned model metadata are retained for each run. GPT-6.2 Astra does not accept custom temperature with reasoning enabled, so its requests omit temperature and use `low` reasoning effort; this difference is recorded in the run manifest and raw rows.

## Important terminology

- Experiment A is **controlled context injection**, not natural retrieval.
- Experiment B is **retrieval-integrated intervention**. Promoted or score-prioritized documents are explicitly marked as interventions.
- Experiment C is **natural retrieval after corpus intervention**.
- Repeated generations over one fixed query/ranking are not independent retrieval attempts.

## Original work

The complete original ZIP contents were copied unchanged to `legacy_phase1/original_layout/`. The new runner does not overwrite or combine those legacy output files with new v2 results.
