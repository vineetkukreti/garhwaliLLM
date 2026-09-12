import { LexemeItem } from '../types';

export const INITIAL_LEXEMES: LexemeItem[] = [
  {
    id: 'LEX-00042',
    gbm: 'ब्वै',
    hi: 'माँ',
    gloss: 'mother',
    pos: 'noun (fem)',
    dialect: 'standard_central',
    status: 'needs review',
    issue: 'gender / honorific usage',
    examples: [{ hi: 'मेरी माँ घर पर है।', gbm: 'म्यरी ब्वै घौर मा च।' }]
  },
  {
    id: 'LEX-00117',
    gbm: 'घौर',
    hi: 'घर',
    gloss: 'home; house',
    pos: 'noun (masc)',
    dialect: 'srinagariya',
    status: 'queued',
    issue: 'dialect variant check',
    examples: [{ hi: 'वह घर गया।', gbm: 'उ घौर ग्यो।' }]
  },
  {
    id: 'LEX-00203',
    gbm: 'रौंदु',
    hi: 'रहता',
    gloss: 'to live / stay (habitual masc.sg)',
    pos: 'verb (habitual)',
    dialect: 'standard_central',
    status: 'queued',
    issue: 'aspect form',
    examples: [{ hi: 'मैं गाँव में रहता हूँ।', gbm: 'मि गौं मा रौंदु छौं।' }]
  },
  {
    id: 'LEX-00305',
    gbm: 'भोल',
    hi: 'कल (आने वाला)',
    gloss: 'tomorrow',
    pos: 'adverb (temporal)',
    dialect: 'general_garhwali',
    status: 'verified',
    issue: 'distinction from काल (yesterday)',
    examples: [{ hi: 'हम कल जाएँगे।', gbm: 'हम भोल जौला।' }]
  },
  {
    id: 'LEX-00412',
    gbm: 'कौथिक',
    hi: 'मेला',
    gloss: 'village fair / festival',
    pos: 'noun (masc)',
    dialect: 'standard_central',
    status: 'verified',
    issue: 'traditional cultural term',
    examples: [{ hi: 'सब लोग मेले में गए।', gbm: 'सब लोग कौथिक मा ग्या।' }]
  },
  {
    id: 'LEX-00508',
    gbm: 'नौनी',
    hi: 'लड़की / बच्ची',
    gloss: 'girl / daughter',
    pos: 'noun (fem)',
    dialect: 'standard_central',
    status: 'verified',
    issue: 'age register',
    examples: [{ hi: 'वह लड़की अच्छा गाती है।', gbm: 'या नौनी बढ़िया गान्दि च।' }]
  }
];
