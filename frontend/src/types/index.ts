export type Route =
  // Workspaces & Reviews
  | 'dashboard'
  | 'queue'
  | 'review'
  | 'lexicon'
  | 'morphology'
  | 'grammar'
  // Model & Testing
  | 'playground'
  | 'benchmark'
  | 'comparison-model'
  // Data Annotation
  | 'annotate'
  // Data Exploration
  | 'explorer'
  | 'sources'
  // Quality Control
  | 'blind'
  | 'comparison'
  | 'adjudication'
  | 'audit'
  // Admin & Release
  | 'analytics'
  | 'import'
  | 'users'
  | 'taxonomy'
  | 'release'
  // Multimodal Labs & Assistant
  | 'voice'
  | 'vision'
  | 'copilot'
  // Workspace Settings
  | 'settings'
  | 'apikeys'
  | 'preferences'
  | 'access'
  // Lifecycle, Specifications & Gallery
  | 'workflow'
  | 'workspaces'
  | 'export'
  | 'states'
  | 'matrix'
  | 'ux-review'
  // Public Portal & Cultural Heritage
  | 'portal'
  | 'about'
  | 'contact'
  | 'manifesto'
  | 'research'
  | 'login';

export type NavItem = {
  route: Route;
  label: string;
  icon: string;
  count?: string;
  badgeTone?: 'green' | 'amber' | 'red' | 'blue' | 'violet';
};

export type NavGroup = {
  label: string;
  items: NavItem[];
};

// ==================== Model Testing & Playground ====================

export type GrammarViolation = {
  id: string;
  title: string;
  description: string;
  severity: 'hard' | 'soft' | 'medium';
  matched_text?: string;
};

export type TranslationResult = {
  source_text: string;
  source_lang: 'hi' | 'gbm' | 'en';
  target_lang: 'hi' | 'gbm' | 'en';
  translation: string;
  latency_ms: number;
  grammar_flags: GrammarViolation[];
  warnings: string[];
  num_beams: number;
  model_version?: string;
  phonetic?: string;
  confidence?: string;
  notes?: string;
};

export type SpeechStatus = {
  model_loaded: boolean;
  model_version: string;
  sarvam_configured: boolean;
  device?: string;
};

// ==================== Model Capability & Diagnostic Level Testing ====================

export type DiagnosticLevel = 'all' | 'level_1_copula' | 'level_2_aspect' | 'level_3_ergative' | 'level_4_postpositions' | 'level_5_proper_nouns' | 'level_6_agri_compounds';

export type DiagnosticTestCase = {
  id: string;
  level: DiagnosticLevel;
  levelName: string;
  category: string;
  hindi: string;
  expectedGarhwali: string;
  targetRule: string;
  commonFailureMode: string;
  candidatePrediction?: string;
  status?: 'passed' | 'failed' | 'untested';
  chrFScore?: number;
  leakageFound?: boolean;
};

export type DiagnosticSuiteResult = {
  totalTests: number;
  passed: number;
  failed: number;
  avgChrF: number;
  leakageRate: number;
  lastRunTimestamp: string;
  levelBreakdown: {
    level: string;
    total: number;
    passed: number;
    chrF: number;
  }[];
};

// ==================== Data Annotation ====================

export type AnnotatorProfile = {
  name: string;
  dialect: string;
  region: string;
};

export type AnnotationTask = {
  item_id: string;
  task_type: 'hi-gbm' | 'gbm-hi';
  domain?: string;
  hindi_seed?: string;
  prompt_hi?: string;
  prompt_gbm?: string;
};

export type AnnotationSubmitPayload = {
  annotator_id: string;
  task_type: 'hi-gbm' | 'gbm-hi';
  item_id: string;
  garhwali: string;
  hindi?: string | null;
  dialect: string;
  region: string;
  flag_note?: string | null;
};

// ==================== Data Explorer & Corpus ====================

export type RecordType = 'sentence_pair' | 'lexeme' | 'morphology' | 'grammar_rule';

export type DatasetSplit = 'all' | 'train' | 'validation' | 'test' | 'gold_human' | 'staging_ai' | 'indicgenbench';

export type UniversalCorpusItem = {
  id: string;
  type: RecordType;
  split: DatasetSplit;
  sourceText: string;
  targetText: string;
  glossEnglish?: string;
  status: 'candidate' | 'reviewed' | 'gold' | 'conflict' | 'curated';
  dialect: string;
  sourceId: string;
  provenance: string;
  tags: string[];
  createdAt: string;
  rawJson?: any;
};

// ==================== Review & Quality Control ====================

export type ReviewDecision = 'correct' | 'needs' | 'reject' | null;

export type LexemeItem = {
  id: string;
  gbm: string;
  hi: string;
  gloss: string;
  pos: string;
  dialect: string;
  status: string;
  issue: string;
  examples?: { hi: string; gbm: string }[];
};

export type MorphologyCell = {
  id: string;
  feature: string;
  slot: string;
  expected: string;
  hindi: string;
  candidate: string;
  state: 'verified' | 'pending' | 'conflict';
  source?: string;
};

export type GrammarRuleItem = {
  id: string;
  title: string;
  category: string;
  severity: 'hard' | 'soft' | 'medium';
  confidence: number;
  examples: number;
  status: string;
  note: string;
  gbm_pattern?: string;
  hindi_contrast?: string;
  violation_regex?: string;
  bilingual_examples: { hi: string; gbm: string }[];
};

export type AuditEvent = {
  time: string;
  user: string;
  action: string;
  itemId: string;
  detail: string;
  tag?: string;
};

// ==================== User Roles & Comprehensive Settings ====================

export type UserRole = 'admin' | 'reviewer' | 'explorer';

export type UserProfile = {
  name: string;
  email: string;
  role: UserRole;
  nativeDialect: string;
  dialectFluency: 'native' | 'heritage' | 'academic' | 'learner';
  affiliation: string;
  bio: string;
  initials: string;
  avatarColor: string;
  isPublicProfile: boolean;
  specializations: string[];
};

export type ReviewerPreferences = {
  devanagariKeyboard: boolean;
  autoPlayAudio: boolean;
  ttsVoice: 'shubh' | 'neerja' | 'ratan';
  audioSpeed: '0.85x' | '1.0x' | '1.15x';
  showGrammarHints: boolean;
  blindMode: boolean;
  devanagariFontSize: 'standard' | 'large' | 'extralarge';
  autoAdvance: boolean;
  defaultDialect: string;
  batchSize: number;
};

export type ApiKeyItem = {
  id: string;
  label: string;
  scope: 'read' | 'translate' | 'admin';
  created: string;
  lastUsed: string;
  revoked?: boolean;
};

export type ApiIntegrationConfig = {
  indictransUrl: string;
  sarvamApiKey: string;
  sarvamEndpoint: string;
  huggingfaceToken: string;
  huggingfaceRepo: string;
  kaggleKey: string;
  webhookUrl: string;
  autoPushGoldSplits: boolean;
  leakageAlertThreshold: number;
};

