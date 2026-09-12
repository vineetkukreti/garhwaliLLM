import { MorphologyCell } from '../types';

export const INITIAL_MORPHOLOGY: MorphologyCell[] = [
  { id: 'M-01', feature: 'copula_present', slot: '1sg (मि / मैं)', expected: 'छौं', hindi: 'हूँ', candidate: 'छौं', state: 'pending', source: 'Chatak 1959 p.144' },
  { id: 'M-02', feature: 'copula_present', slot: '2sg (तू)', expected: 'छै', hindi: 'है / हो', candidate: 'छै', state: 'pending', source: 'Chatak 1959 p.144' },
  { id: 'M-03', feature: 'copula_present', slot: '3sg (उ / यो)', expected: 'च / छ', hindi: 'है', candidate: 'छ', state: 'pending', source: 'Grierson IX-IV p.382' },
  { id: 'M-04', feature: 'copula_present', slot: '3pl (वे / इन)', expected: 'छन', hindi: 'हैं', candidate: 'छन', state: 'verified', source: 'Chatak 1959 p.144' },
  { id: 'M-05', feature: 'copula_past', slot: 'masc.sg', expected: 'छौ', hindi: 'था', candidate: 'छौ', state: 'verified', source: 'Chatak 1959 p.145' },
  { id: 'M-06', feature: 'copula_past', slot: 'fem.sg', expected: 'छी', hindi: 'थी', candidate: 'छी', state: 'verified', source: 'Chatak 1959 p.145' },
  { id: 'M-07', feature: 'copula_past', slot: 'plural', expected: 'छा', hindi: 'थे / थीं', candidate: 'छा', state: 'verified', source: 'Chatak 1959 p.145' },
  { id: 'M-08', feature: 'habitual_aspect', slot: 'masc.sg', expected: '-दु', hindi: '-ता है', candidate: '-दु', state: 'verified', source: 'Chatak 1959 p.148' },
  { id: 'M-09', feature: 'habitual_aspect', slot: 'fem.sg', expected: '-दि', hindi: '-ती है', candidate: '-दी', state: 'conflict', source: 'Chatak 1959 p.148' },
  { id: 'M-10', feature: 'progressive_aspect', slot: 'plural', expected: '-णा', hindi: '-रहे हैं', candidate: '-णा', state: 'pending', source: 'Chatak 1959 p.152' },
  { id: 'M-11', feature: 'future_tense', slot: '1pl', expected: '-ला / -लों', hindi: '-एँगे', candidate: '-ला', state: 'pending', source: 'Chatak 1959 p.165' },
  { id: 'M-12', feature: 'imperative', slot: '2sg (intimate)', expected: 'Stem (जा/खा)', hindi: 'जा/खा', candidate: 'जा', state: 'verified', source: 'Chatak 1959 p.172' }
];
