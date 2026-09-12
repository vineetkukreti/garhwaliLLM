import { UniversalCorpusItem } from '../types';

export const SAMPLE_CORPUS: UniversalCorpusItem[] = [
  {
    id: 'V3-B03-0142',
    type: 'sentence_pair',
    split: 'staging_ai',
    sourceText: 'मैं कल गाँव जा रहा हूँ।',
    targetText: 'मि काल गौं जाणु छौं।',
    glossEnglish: 'I am going to the village tomorrow.',
    status: 'candidate',
    dialect: 'srinagariya',
    sourceId: 'ai_pool_v3_batch_003',
    provenance: 'ai_generated_candidate',
    tags: ['HINDI_LEAKAGE', 'PROGRESSIVE_ASPECT'],
    createdAt: '05 Sep 2026, 18:42',
    rawJson: {
      item_id: 'V3-B03-0142',
      source_lang: 'hi',
      target_lang: 'gbm',
      batch: 'B-03',
      domain: 'daily_life',
      confidence: 0.84,
      generator: 'synthetic-worker-03'
    }
  },
  {
    id: 'V3-B03-0143',
    type: 'sentence_pair',
    split: 'staging_ai',
    sourceText: 'बच्चे स्कूल जाते हैं।',
    targetText: 'बालक स्कूल जान्दा छन।',
    glossEnglish: 'Children go to school.',
    status: 'reviewed',
    dialect: 'standard_central',
    sourceId: 'ai_pool_v3_batch_003',
    provenance: 'human_reviewed_synthetic',
    tags: ['HABITUAL_ASPECT'],
    createdAt: '05 Sep 2026, 18:44',
    rawJson: {
      item_id: 'V3-B03-0143',
      source_lang: 'hi',
      target_lang: 'gbm',
      batch: 'B-03',
      domain: 'education',
      confidence: 0.96
    }
  },
  {
    id: 'GOLD-SENT-0089',
    type: 'sentence_pair',
    split: 'gold_human',
    sourceText: 'माँ खाना बना रही है।',
    targetText: 'ब्वै खाणु बणाणि च।',
    glossEnglish: 'Mother is cooking food.',
    status: 'gold',
    dialect: 'standard_central',
    sourceId: 'human_elicitation_session_04',
    provenance: 'native_speaker_elicitation',
    tags: ['PROGRESSIVE_ASPECT', 'FEMININE_AGREEMENT'],
    createdAt: '06 Sep 2026, 11:20',
    rawJson: {
      item_id: 'GOLD-SENT-0089',
      annotator_id: 'Anita Sharma',
      region: 'Pauri',
      verified_by: 'Priya Mehta',
      quality_gate: 'GOLD_TIER_1'
    }
  },
  {
    id: 'BENCH-IGB-0412',
    type: 'sentence_pair',
    split: 'indicgenbench',
    sourceText: 'सूरज पूर्व में उगता है।',
    targetText: 'घाम पूरब मा उगदु च।',
    glossEnglish: 'The sun rises in the east.',
    status: 'curated',
    dialect: 'standard_central',
    sourceId: 'indicgenbench_test_eval',
    provenance: 'benchmark_eval_only',
    tags: ['BENCHMARK_PROTECTED'],
    createdAt: '01 Sep 2026, 10:00',
    rawJson: {
      item_id: 'BENCH-IGB-0412',
      canary: 'garhwali_eval_canary_2026',
      license: 'eval_only'
    }
  },
  {
    id: 'LEX-00042',
    type: 'lexeme',
    split: 'gold_human',
    sourceText: 'माँ',
    targetText: 'ब्वै',
    glossEnglish: 'mother',
    status: 'candidate',
    dialect: 'standard_central',
    sourceId: 'lexicon_core_117',
    provenance: 'expert_curated_dictionary',
    tags: ['GENDER_NUMBER', 'HONORIFIC'],
    createdAt: '04 Sep 2026, 09:15',
    rawJson: {
      item_id: 'LEX-00042',
      pos: 'noun',
      gender: 'fem',
      citation: 'Dhyani p. 45'
    }
  },
  {
    id: 'LEX-00117',
    type: 'lexeme',
    split: 'gold_human',
    sourceText: 'घर',
    targetText: 'घौर',
    glossEnglish: 'home / house',
    status: 'gold',
    dialect: 'srinagariya',
    sourceId: 'lexicon_core_117',
    provenance: 'expert_curated_dictionary',
    tags: ['DIALECT_VARIANT'],
    createdAt: '04 Sep 2026, 09:30',
    rawJson: {
      item_id: 'LEX-00117',
      pos: 'noun',
      gender: 'masc',
      citation: 'Chatak 1959'
    }
  },
  {
    id: 'MORPH-COPULA-01',
    type: 'morphology',
    split: 'gold_human',
    sourceText: 'हूँ (1sg present copula)',
    targetText: 'छौं',
    glossEnglish: 'am (1st person singular)',
    status: 'curated',
    dialect: 'standard_central',
    sourceId: 'chatak_1959_paradigms',
    provenance: 'expert_curated_linguistic_specification',
    tags: ['MORPHOLOGY', 'COPULA'],
    createdAt: '05 Sep 2026, 12:00',
    rawJson: {
      paradigm: 'copula_present',
      person: '1',
      number: 'sg'
    }
  },
  {
    id: 'RULE-LOCATIVE-MA',
    type: 'grammar_rule',
    split: 'gold_human',
    sourceText: 'में (locative postposition)',
    targetText: 'मा',
    glossEnglish: 'in / inside',
    status: 'curated',
    dialect: 'all_dialects',
    sourceId: 'grammar_rules_expanded_conservative',
    provenance: 'expert_curated_linguistic_specification',
    tags: ['CASE_POSTPOSITION', 'HARD_GUARDRAIL'],
    createdAt: '05 Sep 2026, 12:15',
    rawJson: {
      rule_id: 'postposition_locative_ma',
      severity: 'hard',
      violation_regex: '(?<![\\u0900-\\u097f\\w])में(?![\\u0900-\\u097f\\w])'
    }
  }
];

export const ERROR_TAG_TAXONOMY = [
  { name: 'HINDI_LEAKAGE', desc: 'Hindi form appears unchanged in Garhwali output', color: 'red', count: 46 },
  { name: 'ORTHOGRAPHY', desc: 'Devanagari spelling or diacritic mismatch', color: 'amber', count: 12 },
  { name: 'MISTRANSLATION', desc: 'Semantic drift or incorrect lexical meaning', color: 'red', count: 32 },
  { name: 'MISSING_CONTENT', desc: 'Source meaning omitted in output', color: 'violet', count: 8 },
  { name: 'EXTRA_CONTENT', desc: 'Hallucinated or unsupported additions', color: 'violet', count: 6 },
  { name: 'WORD_ORDER', desc: 'Garhwali SOV constituent order violated', color: 'blue', count: 19 },
  { name: 'MORPHOLOGY', desc: 'Inflection, aspect, or agreement error', color: 'blue', count: 28 },
  { name: 'DIALECT_VARIANT', desc: 'Dialect choice differs from standard', color: 'teal', count: 16 },
  { name: 'GENDER_NUMBER', desc: 'Subject/object gender or number agreement mismatch', color: 'amber', count: 11 },
  { name: 'NEGATION', desc: 'Negation scope or particle (नि/मत) error', color: 'red', count: 9 },
  { name: 'NAMED_ENTITY', desc: 'Proper noun altered or hallucinated', color: 'teal', count: 4 },
  { name: 'PUNCTUATION', desc: 'Spacing or punctuation irregularity', color: 'gray', count: 5 }
];
