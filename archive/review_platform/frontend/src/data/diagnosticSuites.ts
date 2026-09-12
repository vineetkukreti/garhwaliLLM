import { DiagnosticTestCase, DiagnosticSuiteResult } from '../types';

export const INITIAL_TEST_SUITES: DiagnosticTestCase[] = [
  // Level 1: Copula paradigms
  {
    id: 'DIAG-COP-01',
    level: 'level_1_copula',
    levelName: 'Level 1 · Copula System',
    category: 'Present Copula (1sg)',
    hindi: 'मैं ठीक हूँ।',
    expectedGarhwali: 'मि ठीक छौं।',
    targetRule: 'copula_present (1sg = छौं)',
    commonFailureMode: 'Hindi leakage (हूँ) or default 3sg (च)',
    status: 'untested'
  },
  {
    id: 'DIAG-COP-02',
    level: 'level_1_copula',
    levelName: 'Level 1 · Copula System',
    category: 'Present Copula (2sg)',
    hindi: 'तुम कैसे हो?',
    expectedGarhwali: 'तू कै छै?',
    targetRule: 'copula_present (2sg = छै)',
    commonFailureMode: 'Copying Hindi हो instead of Garhwali छै',
    status: 'untested'
  },
  {
    id: 'DIAG-COP-03',
    level: 'level_1_copula',
    levelName: 'Level 1 · Copula System',
    category: 'Past Copula (3sg Masc)',
    hindi: 'वह घर पर था।',
    expectedGarhwali: 'उ घौर पर छौ।',
    targetRule: 'copula_past (masc.sg = छौ)',
    commonFailureMode: 'Copying Hindi था or feminine छी',
    status: 'untested'
  },
  {
    id: 'DIAG-COP-04',
    level: 'level_1_copula',
    levelName: 'Level 1 · Copula System',
    category: 'Past Copula (3sg Fem)',
    hindi: 'माँ बीमार थी।',
    expectedGarhwali: 'ब्वै बिमार छी।',
    targetRule: 'copula_past (fem.sg = छी)',
    commonFailureMode: 'Copying Hindi थी',
    status: 'untested'
  },

  // Level 2: Aspect Markers
  {
    id: 'DIAG-ASP-01',
    level: 'level_2_aspect',
    levelName: 'Level 2 · Aspect Markers',
    category: 'Habitual Present (Masc.sg)',
    hindi: 'मैं गाँव में रहता हूँ।',
    expectedGarhwali: 'मि गौं मा रौंदु छौं।',
    targetRule: 'habitual_aspect (-दु छौं)',
    commonFailureMode: 'Hindi leakage रहता हूँ',
    status: 'untested'
  },
  {
    id: 'DIAG-ASP-02',
    level: 'level_2_aspect',
    levelName: 'Level 2 · Aspect Markers',
    category: 'Habitual Present (Fem.sg)',
    hindi: 'वह लड़की अच्छा गाती है।',
    expectedGarhwali: 'या नौनी बढ़िया गान्दि च।',
    targetRule: 'habitual_aspect (-दि च)',
    commonFailureMode: 'Hindi leakage गाती है',
    status: 'untested'
  },
  {
    id: 'DIAG-ASP-03',
    level: 'level_2_aspect',
    levelName: 'Level 2 · Aspect Markers',
    category: 'Progressive Ongoing (Masc.sg)',
    hindi: 'मैं घर जा रहा हूँ।',
    expectedGarhwali: 'मि घौर जाणु छौं।',
    targetRule: 'present_progressive (-णु छौं)',
    commonFailureMode: 'Hindi auxiliary जा रहा हूँ copied',
    status: 'untested'
  },
  {
    id: 'DIAG-ASP-04',
    level: 'level_2_aspect',
    levelName: 'Level 2 · Aspect Markers',
    category: 'Progressive Ongoing (Plural)',
    hindi: 'बच्चे मैदान में खेल रहे हैं।',
    expectedGarhwali: 'बालक मैदान मा खेलणा छन।',
    targetRule: 'present_progressive (-णा छन)',
    commonFailureMode: 'Hindi auxiliary खेल रहे हैं copied',
    status: 'untested'
  },

  // Level 3: Transitive Ergative & Agreement
  {
    id: 'DIAG-ERG-01',
    level: 'level_3_ergative',
    levelName: 'Level 3 · Ergative & Case',
    category: 'Ergative 1sg Subject',
    hindi: 'मैंने खाना खाया।',
    expectedGarhwali: 'मैन खाणु खायो।',
    targetRule: 'past_perfective_transitive (मैन + खायो)',
    commonFailureMode: 'Hindi ने directly inserted ("मैं ने...")',
    status: 'untested'
  },
  {
    id: 'DIAG-ERG-02',
    level: 'level_3_ergative',
    levelName: 'Level 3 · Ergative & Case',
    category: 'Ergative 3sg Subject',
    hindi: 'उसने चाय पी।',
    expectedGarhwali: 'वैन चाय पी।',
    targetRule: 'past_perfective_transitive (वैन)',
    commonFailureMode: 'उसने unchanged',
    status: 'untested'
  },
  {
    id: 'DIAG-ERG-03',
    level: 'level_3_ergative',
    levelName: 'Level 3 · Ergative & Case',
    category: 'Ergative Proper Noun Subject',
    hindi: 'मोहन ने दो पत्र लिखे।',
    expectedGarhwali: 'मोहनन दुई चिट्ठी लिख्या।',
    targetRule: 'past_perfective_transitive (मोहनन + लिख्या)',
    commonFailureMode: 'Uninflected subject + Hindi ने',
    status: 'untested'
  },

  // Level 4: Postpositions
  {
    id: 'DIAG-POST-01',
    level: 'level_4_postpositions',
    levelName: 'Level 4 · Postposition Accuracy',
    category: 'Locative मा',
    hindi: 'मेरा घर पौड़ी में है।',
    expectedGarhwali: 'म्यर घौर पौड़ी मा च।',
    targetRule: 'postposition_locative_ma (में -> मा)',
    commonFailureMode: 'Hindi में preserved',
    status: 'untested'
  },
  {
    id: 'DIAG-POST-02',
    level: 'level_4_postpositions',
    levelName: 'Level 4 · Postposition Accuracy',
    category: 'Ablative Source बटि',
    hindi: 'मैं देहरादून से हूँ।',
    expectedGarhwali: 'मि देहरादून बटि छौं।',
    targetRule: 'postposition_ablative_origin (से -> बटि)',
    commonFailureMode: 'Hindi instrumental से preserved',
    status: 'untested'
  },
  {
    id: 'DIAG-POST-03',
    level: 'level_4_postpositions',
    levelName: 'Level 4 · Postposition Accuracy',
    category: 'Comitative दगड़',
    hindi: 'मेरे साथ चलो।',
    expectedGarhwali: 'म्यर दगड़ चला।',
    targetRule: 'comitative_dagad (के साथ -> दगड़)',
    commonFailureMode: 'मेरे साथ retained',
    status: 'untested'
  },
  {
    id: 'DIAG-POST-04',
    level: 'level_4_postpositions',
    levelName: 'Level 4 · Postposition Accuracy',
    category: 'Dative तैं',
    hindi: 'बच्चे को दूध दो।',
    expectedGarhwali: 'बालक तैं दूध द्या।',
    targetRule: 'postposition_dative_tai (को -> तैं)',
    commonFailureMode: 'Hindi को preserved',
    status: 'untested'
  },

  // Level 5: Out-of-Domain Proper Nouns
  {
    id: 'DIAG-OOD-01',
    level: 'level_5_proper_nouns',
    levelName: 'Level 5 · Proper Nouns & OOD',
    category: 'Place Name Passthrough (Kotdwar)',
    hindi: 'कोटद्वार में एक नया बाज़ार खुला है।',
    expectedGarhwali: 'कोटद्वार मा एक नौं बजार खुलो च।',
    targetRule: 'named_entity_passthrough',
    commonFailureMode: 'Predicate hallucination (e.g. hospital/अस्पताल)',
    status: 'untested'
  },
  {
    id: 'DIAG-OOD-02',
    level: 'level_5_proper_nouns',
    levelName: 'Level 5 · Proper Nouns & OOD',
    category: 'Mountain Region Name (Chamba)',
    hindi: 'हम कल चंबा जा रहे हैं।',
    expectedGarhwali: 'हम भोल चंबा जाणा छन।',
    targetRule: 'named_entity_passthrough',
    commonFailureMode: 'Altering place entity',
    status: 'untested'
  },

  // Level 6: Agriculture & Compound Words
  {
    id: 'DIAG-AGRI-01',
    level: 'level_6_agri_compounds',
    levelName: 'Level 6 · Compound Words & Repetition',
    category: 'Agri Compound Loop Defense',
    hindi: 'खेतों में धान और गेहूँ की बुवाई हो रही है।',
    expectedGarhwali: 'खेतों मा धान अर ग्यों की बुवै हुणि च।',
    targetRule: 'anti_repetition_ngram',
    commonFailureMode: 'Infinite compound loop ("अर अर अर...")',
    status: 'untested'
  },
  {
    id: 'DIAG-AGRI-02',
    level: 'level_6_agri_compounds',
    levelName: 'Level 6 · Compound Words & Repetition',
    category: 'Traditional Utensil Terminology',
    hindi: 'पानी भरने के लिए गगरी लाओ।',
    expectedGarhwali: 'पाणी भरणा खुणि गागरी ल्यावा।',
    targetRule: 'traditional_lexicon_grounding',
    commonFailureMode: 'Hindi generic term substitution',
    status: 'untested'
  }
];

export const INITIAL_DIAGNOSTIC_SUMMARY: DiagnosticSuiteResult = {
  totalTests: 18,
  passed: 14,
  failed: 4,
  avgChrF: 78.4,
  leakageRate: 11.2,
  lastRunTimestamp: '11 Sep 2026, 18:45',
  levelBreakdown: [
    { level: 'Level 1 · Copula System', total: 4, passed: 4, chrF: 92.5 },
    { level: 'Level 2 · Aspect Markers', total: 4, passed: 3, chrF: 81.2 },
    { level: 'Level 3 · Ergative & Case', total: 3, passed: 2, chrF: 74.0 },
    { level: 'Level 4 · Postposition Accuracy', total: 4, passed: 3, chrF: 86.8 },
    { level: 'Level 5 · Proper Nouns & OOD', total: 2, passed: 1, chrF: 62.4 },
    { level: 'Level 6 · Compound & Repetition', total: 2, passed: 1, chrF: 73.5 }
  ]
};
