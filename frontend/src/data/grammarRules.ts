import { GrammarRuleItem } from '../types';

export const GRAMMAR_RULES_DATA: GrammarRuleItem[] = [
  {
    id: 'copula_present',
    title: 'Present copula paradigm (छौं / छै / च / छन)',
    category: 'morphosyntax',
    severity: 'hard',
    confidence: 95,
    examples: 4,
    status: 'needs field review',
    note: 'Use छौं for 1sg (मि), छै for 2sg (तू), च/छ for 3sg (उ/यो), छन for 3pl (वे/इन). Hindi copulas (है, हूँ, हो, हैं) must NEVER leak into Garhwali.',
    gbm_pattern: 'Subject + {छौं | छै | च | छ | छन}',
    hindi_contrast: 'Subject + {हूँ | है | हो | हैं}',
    violation_regex: '(?<![\\u0900-\\u0963\\u0966-\\u096f\\u0971-\\u097f\\w])(है|हैं|हूँ|हो)(?![\\u0900-\\u0963\\u0966-\\u096f\\u0971-\\u097f\\w])',
    bilingual_examples: [
      { hi: 'मैं ठीक हूँ।', gbm: 'मि ठीक छौं।' },
      { hi: 'तुम कैसे हो?', gbm: 'तू कै छै?' },
      { hi: 'वह मेरा भाई है।', gbm: 'उ म्यर भाई च।' },
      { hi: 'घर में सब ठीक हैं।', gbm: 'घर मा सब ठीक छन।' }
    ]
  },
  {
    id: 'copula_past',
    title: 'Past copula paradigm (छौ / छी / छा)',
    category: 'morphosyntax',
    severity: 'hard',
    confidence: 92,
    examples: 3,
    status: 'curated',
    note: 'Past tense marks gender and number: छौ for masculine singular, छी for feminine singular, छा for plural.',
    gbm_pattern: 'Subject + {छौ | छी | छा}',
    hindi_contrast: 'Subject + {था | थी | थे | थीं}',
    violation_regex: '(?<![\\u0900-\\u0963\\u0966-\\u096f\\u0971-\\u097f\\w])(था|थी|थे|थीं)(?![\\u0900-\\u0963\\u0966-\\u096f\\u0971-\\u097f\\w])',
    bilingual_examples: [
      { hi: 'वह घर पर था।', gbm: 'उ घौर पर छौ।' },
      { hi: 'माँ बीमार थी।', gbm: 'ब्वै बिमार छी।' },
      { hi: 'सब लोग खेत में थे।', gbm: 'सब लोग खेत मा छा।' }
    ]
  },
  {
    id: 'habitual_aspect',
    title: 'Habitual present aspect marker (-दु / -दि / -दा)',
    category: 'tense_aspect',
    severity: 'hard',
    confidence: 93,
    examples: 4,
    status: 'queued',
    note: 'Daily habitual activities take -दु/-दि/-दा instead of Hindi -ता है/-ती है/-ते हैं.',
    gbm_pattern: 'V-{दु | दि | दा | दीं} + {च | छ | छौं | छन}',
    hindi_contrast: 'V-{ता | ती | ते} + {है | हूँ | हो | हैं}',
    violation_regex: '(ता|ती|ते)\\s+(है|हैं|हूँ|हो)(?![\\u0900-\\u0963\\u0966-\\u096f\\u0971-\\u097f\\w])',
    bilingual_examples: [
      { hi: 'मैं गाँव में रहता हूँ।', gbm: 'मि गौं मा रौंदु छौं।' },
      { hi: 'वह लड़की अच्छा गाती है।', gbm: 'या नौनी बढ़िया गान्दि च।' },
      { hi: 'बच्चे स्कूल जाते हैं।', gbm: 'बालक स्कूल जान्दा छन।' }
    ]
  },
  {
    id: 'present_progressive',
    title: 'Progressive participial pattern (-णु / -णि / -णा)',
    category: 'tense_aspect',
    severity: 'hard',
    confidence: 96,
    examples: 4,
    status: 'curated',
    note: 'Ongoing progressive action MUST use verb stem + -णु (masc sg), -णि (fem sg), -णा (pl) followed by copula. Hindi रहा/रही/रहे must never appear.',
    gbm_pattern: 'V-{णु | णि | णा} + {छौं | छै | च | छन}',
    hindi_contrast: 'V-{रहा | रही | रहे} + {हूँ | है | हो | हैं}',
    violation_regex: '(?<![\\u0900-\\u0963\\u0966-\\u096f\\u0971-\\u097f\\w])(रहा|रही|रहे)\\s+(हूँ|है|हो|हैं)(?![\\u0900-\\u0963\\u0966-\\u096f\\u0971-\\u097f\\w])',
    bilingual_examples: [
      { hi: 'मैं घर जा रहा हूँ।', gbm: 'मि घौर जाणु छौं।' },
      { hi: 'माँ खाना बना रही है।', gbm: 'ब्वै खाणु बणाणि च।' },
      { hi: 'बच्चे मैदान में खेल रहे हैं।', gbm: 'बालक मैदान मा खेलणा छन।' }
    ]
  },
  {
    id: 'postposition_locative_ma',
    title: 'Locative postposition मा',
    category: 'case_postposition',
    severity: 'hard',
    confidence: 98,
    examples: 3,
    status: 'curated',
    note: 'Hindi "में" (in, inside) translates strictly to "मा" in Garhwali. Hindi "में" is an automatic leakage violation.',
    gbm_pattern: 'Noun + मा',
    hindi_contrast: 'Noun + में',
    violation_regex: '(?<![\\u0900-\\u0963\\u0966-\\u096f\\u0971-\\u097f\\w])में(?![\\u0900-\\u0963\\u0966-\\u096f\\u0971-\\u097f\\w])',
    bilingual_examples: [
      { hi: 'मेरा घर पौड़ी में है।', gbm: 'म्यर घौर पौड़ी मा च।' },
      { hi: 'खेत में गाय है।', gbm: 'खेत मा गोरू च।' },
      { hi: 'गाँव में सब सुखी हैं।', gbm: 'गौं मा सब सुखी छन।' }
    ]
  },
  {
    id: 'postposition_ablative_origin',
    title: 'Ablative marker बटि / बटे (origin/source only)',
    category: 'case_postposition',
    severity: 'medium',
    confidence: 89,
    examples: 3,
    status: 'queued',
    note: 'Use बटि/बटे strictly for origin, source, path-from, or departure. NEVER use बटि for instrument or company (use दगड़).',
    gbm_pattern: 'Source_Noun + {बटि | बटे}',
    hindi_contrast: 'Source_Noun + से',
    bilingual_examples: [
      { hi: 'मैं देहरादून से हूँ।', gbm: 'मि देहरादून बटि छौं।' },
      { hi: 'पेड़ से सेब गिरा।', gbm: 'डाल बटि स्यो गिरो।' }
    ]
  },
  {
    id: 'postposition_dative_tai',
    title: 'Dative / Accusative marker तैं / तै',
    category: 'case_postposition',
    severity: 'hard',
    confidence: 93,
    examples: 3,
    status: 'curated',
    note: 'Animate direct objects, recipients, and psychological experiencers take तै or तैं. Inanimate objects take zero marker.',
    gbm_pattern: 'Animate_Noun + {तै | तैं}',
    hindi_contrast: 'Animate_Noun + को',
    violation_regex: '(?<![\\u0900-\\u0963\\u0966-\\u096f\\u0971-\\u097f\\w])को(?![\\u0900-\\u0963\\u0966-\\u096f\\u0971-\\u097f\\w])',
    bilingual_examples: [
      { hi: 'बच्चे को दूध दो।', gbm: 'बालक तैं दूध द्या।' },
      { hi: 'पिताजी को नमस्कार कहना।', gbm: 'बाबू तैं नमस्कार कणी।' }
    ]
  },
  {
    id: 'comitative_dagad',
    title: 'Comitative postposition दगड़ (with / accompanying)',
    category: 'case_postposition',
    severity: 'hard',
    confidence: 96,
    examples: 3,
    status: 'curated',
    note: 'Accompaniment ("along with / together with") uses दगड़ or दगड़ि. Hindi "के साथ" is non-Garhwali.',
    gbm_pattern: 'Noun + दगड़',
    hindi_contrast: 'Noun + के साथ',
    violation_regex: '(?<![\\u0900-\\u0963\\u0966-\\u096f\\u0971-\\u097f\\w])के\\s+साथ(?![\\u0900-\\u0963\\u0966-\\u096f\\u0971-\\u097f\\w])',
    bilingual_examples: [
      { hi: 'मेरे साथ चलो।', gbm: 'म्यर दगड़ चला।' },
      { hi: 'वह अपनी माँ के साथ गई।', gbm: 'उ अपणि ब्वै दगड़ गै।' }
    ]
  }
];
