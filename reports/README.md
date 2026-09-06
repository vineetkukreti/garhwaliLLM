# Audit, Evaluation, & Benchmark Reports

This directory stores structured evaluation reports, audit ledgers, diagnostic test results, and benchmark comparisons across model iterations.

## Structure

- `benchmarks/`: Benchmark test results, evaluation splits, and repository metadata.
- `evaluation/`: Linguistic diagnostic suites (`mt5_current_linguistic_diagnostic_v1`, `result_v1`, `result_v2`) and edge-case stress tests.
- `multi_agent_audit/`: Multi-agent 7-point audit results for the v4 production dataset.
- `v4_1_golden_corpus_audit.json`: Official audit certificate for the v4.1 Golden corpus.
- `v4_1_adjudication_ledger.jsonl`: Sentence-level human and automated adjudication decisions.
- `v4_1_quarantine_ledger.jsonl`: Quarantine register documenting filtered, leaked, or dialect-contaminated pairs.
