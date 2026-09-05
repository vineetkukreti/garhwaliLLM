# Verified Sources and Evidence Register

Accessed 30 August 2026. Availability and platform limits may change; recheck before execution.

## Garhwali datasets and initiatives

1. **Google, IndicGenBench FLORES-IN dataset card.** Multi-way professional translations in 29 Indic languages; includes Garhwali (`gbm`), Hindi, and English; CC BY-SA 4.0; explicitly evaluation-only and says not to include benchmark data in LLM pretraining.  
   https://huggingface.co/datasets/google/IndicGenBench_flores_in

2. **Google Research, IndicGenBench repository/paper.** Source repository and benchmark methodology.  
   https://github.com/google-research-datasets/indic-gen-bench/  
   https://arxiv.org/abs/2404.16816

3. **Rachana Gusain, PahariLI.** Repository reports 44,014 labeled training sentences and 11,004 test sentences across Dogri, Garhwali, Kumaoni, and Nepali; repository marked Apache-2.0.  
   https://github.com/rachanagusain/PahariLI

4. **Gusain et al., “Automatic language identification: a case study of Pahari languages,” Language Resources and Evaluation 57 (2023).** Describes the language-identification corpus.  
   https://doi.org/10.1007/s10579-023-09651-6

5. **Arushi Uniyal, “English-Garhwali SMT System - Development and Evaluation” (2019).** Reports 40,000 monolingual Garhwali sentences and a 30,000-pair manually translated English-Garhwali corpus, but the reviewed paper does not supply a verified public download/license.  
   https://www.researchpublish.com/upload/book/English%20Garhwali-6998.pdf

6. **Press Information Bureau, Ministry of Electronics & IT (19 December 2025).** Confirms BHASHINI/Uttarakhand work and community data collection for Garhwali and Kumaoni via Bhashadaan/state initiatives.  
   https://www.pib.gov.in/PressReleasePage.aspx?PRID=2206440

7. **BHASHINI/ULCA.** Official language-data platform; inspect each dataset's current metadata and terms.  
   https://bhashini.gov.in/ulca

8. **Linguistic Data Consortium for Indian Languages.** Official Indian-language resource repository; query for current Garhwali holdings and access terms.  
   https://www.ldcil.org/

9. **Aakhar.** Online Hindi/English/Garhwali/Kumaoni/Jaunsari short dictionary; no training license was verified from the public landing page, so request permission/export.  
   https://aakhar.app/

10. **Wikimedia Incubator Garhwali test wiki.** Open Garhwali pages under Wikimedia terms/licenses.  
    https://incubator.wikimedia.org/wiki/Wp/gbm

11. **VAANI, IISc/ARTPARK and AIKosh listing.** Large district-level multimodal speech initiative; verify exact Garhwali records and license before use.  
    https://vaani.iisc.ac.in/  
    https://aikosh.indiaai.gov.in/home/datasets/details/vaani_multi_modal_multi_lingual_dataset.html

12. **AI4Bharat Indic NLP Catalog.** Discovery catalog, not a blanket data license.  
    https://github.com/AI4Bharat/indicnlp_catalog

12a. **hikinegi, “Garhwali-Dataset.”** Hugging Face dataset with 53 English-to-romanized-Garhwali rows. No dataset card/license metadata was found in the Hugging Face API response reviewed on 31 August 2026, so it is quarantined pending permission review and is not a Hindi-Garhwali Devanagari training source.  
    https://huggingface.co/datasets/hikinegi/Garhwali-Dataset

## Related translation resources

13. **AI4Bharat IndicTrans2.** Official repository lists 22 scheduled Indian languages and does not list Garhwali; useful as a Hindi/English baseline or teacher, not verified native Garhwali support.  
    https://github.com/AI4Bharat/IndicTrans2

14. **IIT Bombay English-Hindi Parallel Corpus.** Large Hindi-English corpus for research/transfer; check the corpus's current terms for the intended release, rather than assuming the code repository license applies to all text.  
    https://github.com/cfiltnlp/IITB-English-Hindi-PC  
    https://aclanthology.org/L18-1548/

## Models and training

15. **Google mT5-small model card.** mT5 pretraining covers 101 languages including Hindi; it requires downstream fine-tuning. Garhwali is not listed.  
    https://huggingface.co/google/mt5-small

16. **Google ByT5-small model card.** Byte-level model designed to handle raw text and show robustness to noise/spelling-sensitive tasks.  
    https://huggingface.co/google/byt5-small

16a. **Google MADLAD-400 3B MT model card and paper.** Translation-oriented Apache-2.0 model; the paper's audited language inventory explicitly includes Garhwali (`gbm`) in Devanagari, with limited reported clean text exposure. Primary stronger-model candidate for a QLoRA experiment.
    https://huggingface.co/google/madlad400-3b-mt
    https://adityakusupati.github.io/pubs/kudugunta23.pdf

16b. **Meta NLLB-200 distilled 600M model card.** Garhwali is absent from the documented language list. The repo's Hindi proxy therefore cannot express distinct Garhwali source/target language identities; retain only as a non-commercial research comparator.
    https://huggingface.co/facebook/nllb-200-distilled-600M

17. **Google TranslateGemma 4B model card.** Translation-focused 4B model considered for the advanced QLoRA experiment; verify current language list and license at use time.  
    https://huggingface.co/google/translategemma-4b-it

18. **Google Gemma QLoRA fine-tuning guide.** Official Colab/Kaggle-oriented QLoRA example and workflow.  
    https://ai.google.dev/gemma/docs/core/huggingface_text_finetune_qlora

19. **Hugging Face Transformers bitsandbytes guide.** Documents 4-bit QLoRA loading/training.  
    https://huggingface.co/docs/transformers/quantization/bitsandbytes

20. **Hugging Face PEFT LoRA reference.** Documents `target_modules="all-linear"` for QLoRA-style adaptation.  
    https://huggingface.co/docs/peft/package_reference/lora

21. **Hugging Face TRL SFT Trainer.** Dataset formats and supervised fine-tuning APIs for causal/chat experiments.  
    https://huggingface.co/docs/trl/sft_trainer

21a. **srivassid, “whisper-small-garhwali.”** Whisper-small automatic speech recognition model tagged Apache-2.0 and linked to ARTPARK-IISc/Vaani in Hugging Face metadata. Useful for transcribing Garhwali audio for a later audio pipeline, not directly for text translation training.  
    https://huggingface.co/srivassid/whisper-small-garhwali

21b. **akritidhasmana, “garhwali-pseudo-train-7h-unlabelled-confidence-filter-0.95.”** Wav2Vec2-BERT CTC ASR model. The model card has no license/training detail beyond an autogenerated stub, so treat as review-required audio auxiliary only.  
    https://huggingface.co/akritidhasmana/garhwali-pseudo-train-7h-unlabelled-confidence-filter-0.95

## Compute platforms

22. **Google Colab FAQ.** Free resources are dynamic/not guaranteed; GPU types/limits vary; free notebooks may run at most roughly 12 hours depending on availability and usage.  
    https://research.google.com/colaboratory/faq.html

23. **Kaggle efficient GPU usage.** Official guidance on free GPU use and weekly quota; current account display is authoritative.  
    https://www.kaggle.com/docs/efficient-gpu-usage

## Evaluation

24. **SacreBLEU.** Reproducible BLEU, chrF/chrF++, TER, and paired significance tests.  
    https://github.com/mjpost/sacrebleu

25. **Freitag et al., “A Large-Scale Study of Human Evaluation for Machine Translation” (TACL 2021).** Supports explicit error analysis based on MQM.  
    https://aclanthology.org/2021.tacl-1.87/

26. **Unbabel WMT22 COMET-DA model card.** Listed XLM-R coverage does not include Garhwali, motivating cautious experimental use only.  
    https://huggingface.co/Unbabel/wmt22-comet-da

## Rights and content platforms

27. **YouTube Terms of Service.** Restricts downloading/reproduction/use except as authorized by the service or with prior permission.  
    https://www.youtube.com/static?template=terms

28. **YouTube Help, License types.** Describes the Creative Commons Attribution option and attribution.  
    https://support.google.com/youtube/answer/2797468

29. **Creative Commons CC BY 4.0 deed and AI-training guidance.** Attribution requirements and AI-training considerations.  
    https://creativecommons.org/licenses/by/4.0/deed.en  
    https://creativecommons.org/using-cc-licensed-works-for-ai-training-2/

30. **Wikimedia Foundation Terms of Use.** Licensing and attribution requirements for reused Wikimedia text.  
    https://foundation.wikimedia.org/wiki/Policy:Terms_of_Use

## Linguistic Extraction v2 Sources (Grammar & Lexicon)

31. **Central Garhwali Linguistic Specification Reference Base.**
    - **Local Primary Artifact (present on disk in repository):**
      `source_material/garhwali_hindi_glossary_412073652.docx` — 702-row tabular glossary (yielding 510 clean Devanagari lexical pairs), directly parsed and housed within the repository.
    - **External Scholarly Reference Treatises (External Bibliographic Citations):**
      1. *Dr. Govind Chatak (1959)*, **Garhwali Bhasha ki Vyakaranik Sanrachna** (Dehradun: Sahitya Sadan). Consulted as the linguistic reference treatise for Central Garhwali grammatical paradigms, ergative case concord (-न), oblique stems, and aspect markers (-दु/-दि/-दा). **Note:** Physical print editions / scans are external library holdings and are NOT stored inside this git repository.
      2. *Sir George A. Grierson (1916)*, **Linguistic Survey of India**, Vol. IX, Indo-Aryan Family: Central Group, Part IV, Pahari Languages and Gujuri (Calcutta: Office of the Superintendent of Government Printing). Consulted for Central Garhwali (Srinagariya) verbal inflection paradigms and case postpositions. **Note:** External scholarly archive treatise; original physical volumes / external scans are NOT housed within this git repository.
    - **Quality Status:** `expert_curated_linguistic_specification`; `human_verified: false` and `training_ready_gold: false` until native-speaker field validation is conducted.

## Evidence limitations

- No large, openly downloadable Garhwali-Hindi training corpus with clearly verified record-level rights was found in the reviewed official/research sources.
- The existence of a 30k English-Garhwali corpus is supported by a paper, but access and reuse rights remain unresolved.
- BHASHINI/Uttarakhand data collection is officially documented, but current public availability must be checked inside ULCA or with the institutions.
- Public repository licenses do not always establish provenance of every underlying text; conduct a source audit before commercial release.
- Platform/model quotas, versions, and supported-language lists change; pin and record exact revisions used in experiments.

