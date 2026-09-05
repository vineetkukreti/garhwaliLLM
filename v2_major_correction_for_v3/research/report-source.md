# Canonical Research Synthesis

Audience: AI engineer with ML experience but no prior LLM fine-tuning project.  
Date: 30 August 2026.  
Scope: text translation first; Garhwali-Hindi primary, Garhwali-English secondary; 6 GB laptop GPU plus free Colab/Kaggle.

## Executive finding

The feasible path is supervised fine-tuning of multilingual encoder-decoder models, beginning with mT5-small and ByT5-small. A 4B translation-specialized QLoRA run is an advanced comparison, not the first milestone. The data program must create its own rights-clean parallel corpus while using IndicGenBench only as a protected benchmark.

## Consequential evidence summary

- IndicGenBench supplies professional multi-way Garhwali/Hindi/English benchmark translations and explicitly prohibits benchmark use in pretraining.
- PahariLI supplies open-repository monolingual labeled Garhwali data but not translations; record-level provenance still merits audit.
- A 2019 paper reports a 30k English-Garhwali corpus, but no verified public download/license was found.
- Government sources confirm active BHASHINI/Uttarakhand Garhwali/Kumaoni data-collection efforts; availability is not guaranteed by the announcement.
- Aakhar is a promising current multilingual Uttarakhand dictionary but its landing page does not grant bulk training rights.
- YouTube terms make uncontrolled downloading inappropriate; use valid CC BY content or explicit permission, with third-party rights review.
- Colab resources are dynamic and free sessions may terminate; Kaggle offers a weekly GPU quota. Both are useful for fine-tuning when checkpoints are durable.

## Limitations

Dataset catalogs and platform availability continue to change. Some interactive government catalogs do not expose complete searchable metadata to this research environment. The project therefore includes an acquisition/outreach workflow instead of claiming that unverified datasets are usable.

## Research stop reason

Targeted searches converged on the same small set of Garhwali resources. Additional generic web results were primarily secondary descriptions, copyrighted publications without reuse terms, unrelated language pairs, or current initiatives without downloadable data. Further progress now depends more on direct institutional outreach and native-speaker corpus creation than additional broad web search.

