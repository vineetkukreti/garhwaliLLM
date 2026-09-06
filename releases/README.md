# Official Release Archives & Artifacts

This directory houses compressed archives of datasets and release bundles across project milestones.
Actual binary archives (*.zip) are tracked via SHA256 checksums and ignored by Git to maintain repository health.

## Release Index

| Version | Archive File | Purpose | Checksum Manifest |
|---|---|---|---|
| **v2** | `v2/garhwali_v2_defensible_data.zip` | Defensible 10k Silver dataset + 20k SFT corpus | `data/v2/garhwali_hindi_defensible_10k_summary.json` |
| **v3** | `v3/garhwali_v3_gold_expansion_data.zip` | 5,000-pair Grammar-grounded gold expansion splits | `data/staging/v3_splits/split_report.json` |
| **v4** | `v4/garhwali_v4_production_data.zip` | Multi-source grounded production dataset splits | `data/staging/v4_splits/split_report.json` |
| **v4.1 Gold** | `v4/garhwali_v4_1_gold_corpus.zip` | Audited and adjudicated Golden Release corpus | `data/manifests/v4_1_release_manifest.sha256` |
| **Benchmarks** | `benchmarks/garhwali_mt_results_20260905-0704.zip` | Historical 3.5GB comprehensive evaluation run archive | Internal archive |

To verify the integrity of the v4.1 Golden release archive:
```bash
sha256sum -c data/manifests/v4_1_release_manifest.sha256
```
