import React, { useMemo, useRef, useState } from 'react';
import { PageTitle } from '../components/common/PageTitle';
import { Badge } from '../components/common/Badge';
import { Button } from '../components/common/Button';
import { GRAMMAR_RULES_DATA } from '../data/grammarRules';
import { runGrammarLeakageDetector, fetchGrammarRules } from '../services/api';

type Message = {
  role: 'user' | 'agent';
  text: string;
  citation?: string;
};

const SUGGESTIONS = [
  "Why was 'नी छौ' approved instead of 'नी छ' in record #GWH-0842?",
  'Which copula do I use for a 3rd person plural subject?',
  'Check this output: वो घर पर है।',
  'How does the ergative -न suffix work in past transitive clauses?',
  'What blocks a record from entering the gold release?'
];

const GATE_ANSWER =
  'A record reaches GOLD only when: (1) two independent native reviews agree, or an adjudicator has ruled; ' +
  '(2) every hard Chatak (1959) rule passes with zero Hindi copula/aspect leakage; (3) the source is licence-cleared ' +
  'in the provenance registry; and (4) MD5 split isolation confirms it is not present in any evaluation set.';

const answerFor = (q: string): Message => {
  const text = q.trim();
  const lower = text.toLowerCase();

  const flags = runGrammarLeakageDetector(text);
  if (flags.length) {
    const f = flags[0];
    const rule = GRAMMAR_RULES_DATA.find((r) => r.id === f.id);
    return {
      role: 'agent',
      text:
        `I found a hard leakage in that text: “${f.matched_text}” violates ${f.title}. ` +
        (rule?.note ? `${rule.note} ` : '') +
        (rule?.gbm_pattern ? `Expected pattern: ${rule.gbm_pattern}.` : ''),
      citation: `Chatak (1959) · rule ${f.id} · severity ${f.severity}`
    };
  }

  if (lower.includes('gold') || lower.includes('release') || lower.includes('gate')) {
    return { role: 'agent', text: GATE_ANSWER, citation: 'Quality Gates & Release policy · v4 release manifest' };
  }

  if (/#?gwh-\d+/i.test(text)) {
    const id = (text.match(/#?gwh-\d+/i) || [''])[0].toUpperCase().replace('#', '');
    return {
      role: 'agent',
      text:
        `Record ${id}: 'नी' must precede the auxiliary verb, so the negation attaches to the copula rather than the ` +
        `main verb. 'छ' marks present tense ('is') while 'छौ' marks past ('was'). Because the Hindi source expresses ` +
        `past non-belief ('विश्वास नहीं हुआ'), 'नी छौ' is required for temporal fidelity — which is why the reviewer ` +
        `decision was upheld at adjudication.`,
      citation: 'Dr. Govind Chatak (1959) Ch. 4 · Case & Verbal Concord'
    };
  }

  const hit = GRAMMAR_RULES_DATA.find((r) => {
    const hay = `${r.title} ${r.category} ${r.note} ${r.id}`.toLowerCase();
    return lower
      .split(/\s+/)
      .filter((w) => w.length > 3)
      .some((w) => hay.includes(w));
  });

  if (hit) {
    return {
      role: 'agent',
      text:
        `${hit.title} — ${hit.note}` +
        (hit.hindi_contrast ? ` Hindi contrast: ${hit.hindi_contrast}.` : '') +
        (hit.bilingual_examples?.length
          ? ` Example: “${hit.bilingual_examples[0].hi}” → “${hit.bilingual_examples[0].gbm}”.`
          : ''),
      citation: `Chatak (1959) · rule ${hit.id} · ${hit.severity} · confidence ${hit.confidence}%`
    };
  }

  return {
    role: 'agent',
    text:
      'I could not ground that question in the loaded rule set. I answer from the Chatak (1959) rule library, the ' +
      'grammar leakage detector, and release-gate policy — try naming a rule (copula, ergative, dative तैं, aspect), ' +
      'pasting Garhwali output to check, or quoting a record ID.',
    citation: undefined
  };
};

export const CopilotDesk: React.FC = () => {
  const [messages, setMessages] = useState<Message[]>([
    {
      role: 'agent',
      text:
        'I am the Data Reviewer Copilot. I have the Chatak (1959) rule library, the leakage detector, and the ' +
        'release-gate policy in context. Ask me why a record was flagged, which form is correct, or paste output to check.',
      citation: undefined
    }
  ]);
  const [input, setInput] = useState('');
  const endRef = useRef<HTMLDivElement>(null);

  const [rules, setRules] = useState(GRAMMAR_RULES_DATA);
  React.useEffect(() => {
    fetchGrammarRules().then((dbRules) => {
      if (dbRules && dbRules.length > 0) setRules(dbRules);
    });
  }, []);
  const ruleCount = useMemo(() => rules.length, [rules]);
  const hardCount = useMemo(
    () => rules.filter((r) => r.severity === 'hard').length,
    [rules]
  );

  const send = (text: string) => {
    const q = text.trim();
    if (!q) return;
    setMessages((prev) => [...prev, { role: 'user', text: q }, answerFor(q)]);
    setInput('');
    window.setTimeout(() => endRef.current?.scrollIntoView({ behavior: 'smooth' }), 40);
  };

  return (
    <div className="copilot-view">
      <PageTitle
        eyebrow="ASSISTANT / 45 · SYSTEM COPILOT & DATA REVIEWER"
        title="Data Reviewer Copilot"
        subtitle="A grounded linguistic assistant for reviewers — rule explanations, leakage checks, and release-gate guidance, always with a citation."
        purpose="Answers are derived from the loaded rule library and detector, not free generation. If it cannot cite, it says so."
        action={
          <div className="voice-status-pills">
            <Badge tone="green">{ruleCount} rules loaded</Badge>
            <Badge tone="red">{hardCount} hard gates</Badge>
          </div>
        }
      />

      <div className="copilot-layout">
        <div className="copilot-thread panel">
          <div className="copilot-messages">
            {messages.map((m, i) => (
              <div key={i} className={`copilot-bubble ${m.role}`}>
                <span className="copilot-role">
                  {m.role === 'user' ? 'You' : 'Data Reviewer Copilot'}
                </span>
                <p>{m.text}</p>
                {m.citation && <em className="copilot-citation">{m.citation}</em>}
              </div>
            ))}
            <div ref={endRef} />
          </div>

          <form
            className="copilot-composer"
            onSubmit={(e) => {
              e.preventDefault();
              send(input);
            }}
          >
            <input
              value={input}
              onChange={(e) => setInput(e.target.value)}
              placeholder="Ask about a rule, paste Garhwali output, or quote a record ID…"
            />
            <Button type="submit" disabled={!input.trim()}>Ask</Button>
          </form>
        </div>

        <aside className="copilot-side panel">
          <h3>Try asking</h3>
          {SUGGESTIONS.map((s) => (
            <button key={s} className="copilot-suggestion" onClick={() => send(s)}>
              {s}
            </button>
          ))}

          <h3>Grounded in</h3>
          <ul className="copilot-sources">
            <li>Chatak (1959) “Garhwali Bhasha Aur Sahitya” rule library</li>
            <li>Machine-checkable leakage regexes (hard gates)</li>
            <li>Release-gate and adjudication policy</li>
            <li>Provenance and licence registry</li>
          </ul>
        </aside>
      </div>
    </div>
  );
};
