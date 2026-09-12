export const SOURCES_DATA = [
  {
    name: 'v1 Classical Baseline (Chatak & Grierson)',
    path: 'resources/sources/v1_classical_baseline',
    records: 48,
    provenance: 'expert_curated_linguistic_specification',
    status: 'verified',
    tone: 'green',
    license: 'Academic Reference (Fair Use Linguistic Specification)'
  },
  {
    name: 'V3 AI Candidate Batches (B-01 .. B-34)',
    path: 'data/staging/v3_candidates',
    records: 5000,
    provenance: 'ai_generated_candidate',
    status: 'candidate / SILVER',
    tone: 'amber',
    license: 'Synthetic Internal Staging (Needs Native Review)'
  },
  {
    name: 'V4 Archival, Lexicon & University Data',
    path: 'resources/sources/v4_archival_and_university',
    records: 8642,
    provenance: 'mixed_provenance_archival',
    status: 'mixed review',
    tone: 'violet',
    license: 'University Research & Archival Dhyani/Benjwal'
  },
  {
    name: 'IndicGenBench Benchmark',
    path: 'data/benchmark/indicgenbench',
    records: 2000,
    provenance: 'benchmark_eval_only',
    status: 'evaluation only',
    tone: 'blue',
    license: 'CC-BY 4.0 (Canary Protected, strictly no training)'
  }
];
