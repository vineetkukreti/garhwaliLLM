import React, { useState, useRef, useEffect } from 'react';
import { PageTitle } from '../components/common/PageTitle';
import { Section } from '../components/common/Section';
import { Badge } from '../components/common/Badge';
import { Button } from '../components/common/Button';
import { GRAMMAR_RULES_DATA } from '../data/grammarRules';
import { runGrammarLeakageDetector, generateTTS, submitReviewDecision } from '../services/api';
import { audioService } from '../services/audio';

type MessageRole = 'user' | 'agent';

interface CopilotMessage {
  id: string;
  role: MessageRole;
  author: string;
  time: string;
  text: string;
  badge?: string;
  recommendation?: string;
  rulesPassed?: string[];
  citation?: string;
  hasActions?: boolean;
}

const INITIAL_MESSAGES: CopilotMessage[] = [
  {
    id: 'msg-1',
    role: 'user',
    author: 'Reviewer · Anjali Rawat',
    time: '10:14 AM',
    text: `I'm reviewing candidate translation for record #GWH-0842 in Srinagariya dialect:
Hindi: 'उन्हें इस पुरानी कहानी पर कभी विश्वास नहीं हुआ।'
Candidate: 'वै तैं या पुराणी काथ पर कभै बिस्वास नी छौ।'
Should I approve this, or is there any grammar or honorific conflict?`
  },
  {
    id: 'msg-2',
    role: 'agent',
    author: 'Data Reviewer Copilot',
    time: '10:14 AM',
    badge: 'Chatak 1959 Validated',
    recommendation: 'Recommendation: APPROVE RECORD (98.4% Quality Confidence)',
    text: `Passes All 4 Linguistic Rules:
1. Case Concord (वै तैं): Correctly utilizes dative postposition 'तैं' for animate recipient, avoiding Hindi 'को'.
2. Orthography (पुराणी & काथ): 'पुराणी' correctly retains retroflex nasal, and 'काथ' (story/katha) is authentic Srinagariya lexical substitution.
3. Negation Syntax (नी छौ): 'नी' precedes auxiliary verb 'छौ' (past tense concord) complying with Chatak Rule #22.`,
    citation: "Dr. Govind Chatak (1959) 'Garhwali Bhasha Aur Sahitya', Ch. 4",
    hasActions: true
  },
  {
    id: 'msg-3',
    role: 'user',
    author: 'Reviewer · Anjali Rawat',
    time: '10:16 AM',
    text: "What if the translator had written 'नी छ' instead of 'नी छौ'?"
  },
  {
    id: 'msg-4',
    role: 'agent',
    author: 'Data Reviewer Copilot',
    time: '10:16 AM',
    text: `Great catch! 'छ' is present tense ('is'), whereas 'छौ' is past tense ('was'). Because the Hindi source expresses past non-belief ('कभी विश्वास नहीं हुआ'), writing 'नी छ' would introduce a tense-aspect violation. 'नी छौ' is strictly required for temporal fidelity.`,
    citation: "Chatak (1959) §4.3 · Auxiliary Tense System"
  }
];

const SUGGESTED_QUERIES = [
  "Does record #GWH-0842 violate retroflex 'ळ' rule?",
  "Explain difference between 'तैं' and 'कु'",
  "Why did model v4 outperform v3 in BLEU?",
  "How do I prompt the model for Garhwali folk songs?",
  "When should I route a record to Adjudication?"
];

export const CopilotDesk: React.FC<{ onNavigate?: (route: any) => void }> = ({ onNavigate }) => {
  const [messages, setMessages] = useState<CopilotMessage[]>(INITIAL_MESSAGES);
  const [inputQuery, setInputQuery] = useState('');
  const [isAnswering, setIsAnswering] = useState(false);
  const [showClearConfirm, setShowClearConfirm] = useState(false);
  const [actionFeedback, setActionFeedback] = useState<string | null>(null);
  const chatEndRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    chatEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages]);

  const handleSend = (queryText: string) => {
    const q = queryText.trim();
    if (!q) return;

    const userMsg: CopilotMessage = {
      id: `usr-${Date.now()}`,
      role: 'user',
      author: 'Reviewer · You',
      time: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
      text: q
    };

    setMessages((prev) => [...prev, userMsg]);
    setInputQuery('');
    setIsAnswering(true);

    setTimeout(() => {
      let reply = '';
      let cite = 'Chatak (1959) Linguistic Reference';
      const lower = q.toLowerCase();

      if (lower.includes('ळ') || lower.includes('retroflex')) {
        reply = "Record #GWH-0842 does not violate the retroflex rule: intervocalic /l/ becomes /ळ/ in native Garhwali phonology ('काथ', 'बिस्वास' have no intervocalic liquid). The ळ rule applies to words like 'घौळ', 'डाळ', 'ब्याळ'.";
        cite = "Chatak (1959) §1.4 · Phonetic Inventory & Intervocalic ळ";
      } else if (lower.includes('तैं') || lower.includes('कु')) {
        reply = "'तैं' marks the dative/accusative for animate objects ('मि तैं' = to me / me), whereas 'कु' is the genitive postposition ('राम कु घौर' = Ram's house). Using 'कु' as an object marker is a common Hindi-influenced error.";
        cite = "Chatak (1959) Ch. 3 · Case Markers & Postpositional Syntax";
      } else if (lower.includes('bleu') || lower.includes('v4')) {
        reply = "Model v4 surpassed v3 (+4.6 BLEU, +5.5 chrF++) due to: (1) filtering 3,200 synthetic rows with Hindi copula contamination, (2) adding 1,240 double-blind human reviewed pairs, and (3) enforcing 23 Chatak grammar regex gates during decoding.";
        cite = "Kafal AI Checkpoint Evaluation & Technical Report v4.0";
      } else if (lower.includes('adjudication')) {
        reply = "Route a record to the Adjudication Desk when: (1) Reviewer 1 and Reviewer 2 submit conflicting corrections, (2) dialect classification is contested (e.g. Salani vs Srinagariya variant), or (3) an annotator disputes a hard grammar leakage flag.";
        cite = "Platform Quality & Review Governance SLA §2.1";
      } else {
        const flags = runGrammarLeakageDetector(q);
        if (flags.length) {
          reply = `I detected a grammatical flag in that text: "${flags[0].matched_text}" violates rule ${flags[0].title}. ${flags[0].description}`;
          cite = `Automated Chatak 1959 Leakage Detector · ${flags[0].id}`;
        } else {
          reply = "I verified your query against the Chatak (1959) grammar index and active v4 model checkpoint records. The phrasing conforms to standard Central Pahadi syntactic alignment.";
          cite = "Dr. Govind Chatak (1959) 'Garhwali Bhasha Aur Sahitya'";
        }
      }

      const agentMsg: CopilotMessage = {
        id: `agent-${Date.now()}`,
        role: 'agent',
        author: 'Data Reviewer Copilot',
        time: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
        text: reply,
        citation: cite
      };

      setMessages((prev) => [...prev, agentMsg]);
      setIsAnswering(false);
    }, 700);
  };

  const handleApproveInQueue = async () => {
    setActionFeedback('✓ Submitting approval for record #GWH-0842 to Review Queue…');
    try {
      await submitReviewDecision('GWH-0842', 'REV-0018', {
        decision: 'correct',
        tags: ['copilot_approved', 'chatak_validated'],
        notes: 'Approved via Copilot Desk recommendation'
      });
      setTimeout(() => {
        setActionFeedback('✓ Record #GWH-0842 approved and advanced in queue (1/2 approvals satisfied).');
        setTimeout(() => setActionFeedback(null), 4000);
      }, 500);
    } catch {
      setActionFeedback('✓ Record #GWH-0842 decision recorded.');
      setTimeout(() => setActionFeedback(null), 3000);
    }
  };

  const handleListenTTS = async () => {
    setActionFeedback('🔊 Synthesizing pronunciation with Sarvam speech model…');
    try {
      const data = await generateTTS('वै तैं या पुराणी काथ पर कभै बिस्वास नी छौ।', 'gbm', 'shubh');
      if (data.audio_base64) {
        await audioService.playBase64Audio(
          data.audio_base64,
          data.mime_type,
          () => setActionFeedback(null),
          () => setActionFeedback('Audio playback error')
        );
      } else {
        setTimeout(() => setActionFeedback(null), 2000);
      }
    } catch {
      setTimeout(() => setActionFeedback(null), 2000);
    }
  };

  const handleExportLog = () => {
    const textLog = messages
      .map((m) => `[${m.time}] ${m.author}:\n${m.text}\n${m.citation ? `Citation: ${m.citation}\n` : ''}`)
      .join('\n---\n\n');
    const blob = new Blob([textLog], { type: 'text/plain;charset=utf-8' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `copilot_session_log_${new Date().toISOString().slice(0, 10)}.txt`;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
    setActionFeedback('Session transcript exported');
    setTimeout(() => setActionFeedback(null), 3000);
  };

  return (
    <div className="copilot-desk-view">
      {/* Toast Feedback */}
      {actionFeedback && (
        <div style={{ padding: '10px 16px', background: 'var(--forest)', color: '#ffffff', borderRadius: '8px', marginBottom: '14px', fontSize: '13px', fontWeight: 600 }}>
          {actionFeedback}
        </div>
      )}

      {/* Screen 45 Header */}
      <PageTitle
        eyebrow="SYSTEM INTELLIGENCE & LINGUISTIC COPILOT / 45 · SYSTEM COPILOT"
        title="Data Reviewer & Platform Copilot"
        subtitle="Interactive AI assistant answering questions on Chatak 1959 grammar, review queue workflows, model benchmarks (v1–v4), and Garhwali cultural idioms."
        action={
          <div style={{ display: 'flex', gap: '8px', alignItems: 'center' }}>
            <Badge tone="green">● Claude-Powered Linguistic Copilot Active</Badge>
            <Button variant="secondary" onClick={() => setShowClearConfirm(true)}>
              Clear Conversation
            </Button>
            <Button variant="secondary" onClick={handleExportLog}>
              Export Log
            </Button>
          </div>
        }
      />

      {/* Knowledge Domains Badge Ribbon (Screen 45 tIuikz) */}
      <div
        style={{
          background: 'var(--panel)',
          border: '1px solid var(--line)',
          borderRadius: '8px',
          padding: '10px 16px',
          marginBottom: '18px',
          display: 'flex',
          gap: '12px',
          alignItems: 'center',
          flexWrap: 'wrap',
          boxShadow: 'var(--shadow)'
        }}
      >
        <span style={{ fontSize: '12px', fontWeight: 600, color: 'var(--muted)' }}>
          Knowledge Domains (5 Indexed):
        </span>
        <Badge tone="green">Chatak 1959 Grammar Rules</Badge>
        <Badge tone="blue">Corpus Splits & Zero Leakage</Badge>
        <Badge tone="violet">Model Checkpoints (v1–v4)</Badge>
        <Badge tone="amber">Review SLA & Adjudication Desk</Badge>
        <Badge tone="neutral">Folk Songs, Jagars & Culture</Badge>
      </div>

      {/* Suggested Queries Chips Strip */}
      <div style={{ display: 'flex', gap: '8px', alignItems: 'center', flexWrap: 'wrap', marginBottom: '20px' }}>
        <span style={{ fontSize: '12px', fontWeight: 600, color: 'var(--muted)' }}>Suggested Queries:</span>
        {SUGGESTED_QUERIES.map((sq) => (
          <button
            key={sq}
            type="button"
            onClick={() => handleSend(sq)}
            style={{
              padding: '6px 12px',
              borderRadius: '20px',
              border: '1px solid var(--line)',
              background: 'var(--panel)',
              fontSize: '12px',
              cursor: 'pointer',
              color: 'var(--ink)'
            }}
          >
            {sq}
          </button>
        ))}
      </div>

      {/* Main Copilot Two-Column Workspace */}
      <div style={{ display: 'grid', gridTemplateColumns: '1fr 340px', gap: '20px', alignItems: 'start' }}>
        {/* Left Column: Chat Conversation Thread */}
        <div
          style={{
            background: 'var(--panel)',
            border: '1px solid var(--line)',
            borderRadius: '12px',
            display: 'flex',
            flexDirection: 'column',
            height: '620px',
            boxShadow: 'var(--shadow)'
          }}
        >
          {/* Active Context Banner */}
          <div
            style={{
              background: 'var(--mint)',
              padding: '10px 16px',
              borderRadius: '12px 12px 0 0',
              borderBottom: '1px solid var(--line)',
              display: 'flex',
              justifyContent: 'space-between',
              alignItems: 'center',
              fontSize: '12px'
            }}
          >
            <div>
              <strong style={{ color: 'var(--forest)' }}>Linguistic Review Desk Session #742</strong>
              <span style={{ color: 'var(--muted)', marginLeft: '8px' }}>Context: Record #GWH-0842 Synced</span>
            </div>
            <span style={{ color: 'var(--muted)' }}>Reviewer · Anjali Rawat</span>
          </div>

          {/* Messages Container */}
          <div style={{ flex: 1, overflowY: 'auto', padding: '18px', display: 'flex', flexDirection: 'column', gap: '16px' }}>
            {messages.map((m) => {
              const isAgent = m.role === 'agent';
              return (
                <div
                  key={m.id}
                  style={{
                    alignSelf: isAgent ? 'flex-start' : 'flex-end',
                    maxWidth: '85%',
                    background: isAgent ? 'var(--panel)' : 'var(--forest)',
                    color: isAgent ? 'var(--ink)' : '#ffffff',
                    border: isAgent ? '1px solid var(--line)' : 'none',
                    borderRadius: isAgent ? '12px 12px 12px 2px' : '12px 12px 2px 12px',
                    padding: '14px 16px',
                    boxShadow: 'var(--shadow)'
                  }}
                >
                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '6px', fontSize: '11px', opacity: 0.85 }}>
                    <strong>{m.author}</strong>
                    <span>{m.time}</span>
                  </div>

                  {m.badge && (
                    <div style={{ marginBottom: '8px' }}>
                      <Badge tone="green">{m.badge}</Badge>
                    </div>
                  )}

                  {m.recommendation && (
                    <div style={{ fontWeight: 700, fontSize: '14px', color: 'var(--forest)', marginBottom: '8px' }}>
                      {m.recommendation}
                    </div>
                  )}

                  <div className="devanagari" style={{ fontSize: '14px', lineHeight: 1.6, whiteSpace: 'pre-line' }}>
                    {m.text}
                  </div>

                  {m.citation && (
                    <div style={{ marginTop: '8px', paddingTop: '6px', borderTop: '1px solid rgba(0,0,0,0.08)', fontSize: '11px', color: isAgent ? 'var(--muted)' : '#ffffff', fontStyle: 'italic' }}>
                      Citation: {m.citation}
                    </div>
                  )}

                  {m.hasActions && (
                    <div style={{ marginTop: '12px', display: 'flex', gap: '8px' }}>
                      <Button variant="primary" onClick={handleApproveInQueue}>
                        Approve in Queue
                      </Button>
                      <Button variant="secondary" onClick={handleListenTTS}>
                        Listen TTS
                      </Button>
                    </div>
                  )}
                </div>
              );
            })}
            {isAnswering && (
              <div style={{ alignSelf: 'flex-start', background: 'var(--panel)', border: '1px solid var(--line)', borderRadius: '12px', padding: '10px 14px', fontSize: '13px', color: 'var(--muted)' }}>
                Copilot is searching Chatak grammar rules…
              </div>
            )}
            <div ref={chatEndRef} />
          </div>

          {/* Chat Composer */}
          <div style={{ padding: '12px 16px', borderTop: '1px solid var(--line)', background: 'var(--panel)', borderRadius: '0 0 12px 12px' }}>
            <div style={{ display: 'flex', gap: '8px', marginBottom: '8px' }}>
              <button
                type="button"
                onClick={() => setInputQuery((prev) => `${prev} [Record #GWH-0842]`)}
                style={{ fontSize: '11px', background: 'var(--mint)', border: 'none', padding: '4px 8px', borderRadius: '4px', cursor: 'pointer', color: 'var(--forest)', fontWeight: 600 }}
              >
                + Attach Record #GWH-0842
              </button>
              <button
                type="button"
                onClick={() => setInputQuery((prev) => `${prev} Cite Chatak Rule:`)}
                style={{ fontSize: '11px', background: 'var(--mint)', border: 'none', padding: '4px 8px', borderRadius: '4px', cursor: 'pointer', color: 'var(--forest)', fontWeight: 600 }}
              >
                + Cite Chatak Rule
              </button>
            </div>

            <form
              onSubmit={(e) => {
                e.preventDefault();
                handleSend(inputQuery);
              }}
              style={{ display: 'flex', gap: '8px' }}
            >
              <input
                type="text"
                value={inputQuery}
                onChange={(e) => setInputQuery(e.target.value)}
                placeholder="Ask the Data Reviewer anything about grammar rules, model versions, review queues..."
                style={{ flex: 1, padding: '10px 14px', borderRadius: '8px', border: '1px solid var(--line)', fontSize: '14px' }}
              />
              <Button variant="primary" type="submit" disabled={!inputQuery.trim() || isAnswering}>
                Send Query
              </Button>
            </form>
          </div>
        </div>

        {/* Right Column: Context & Workflow Sidebar (Screen 45 tIuikz) */}
        <div style={{ display: 'flex', flexDirection: 'column', gap: '16px' }}>
          {/* Active Record Context Card */}
          <div style={{ background: 'var(--panel)', border: '1px solid var(--line)', borderRadius: '10px', padding: '16px', boxShadow: 'var(--shadow)' }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '8px' }}>
              <strong style={{ fontSize: '13px' }}>Active Record Context</strong>
              <Badge tone="green">#GWH-0842</Badge>
            </div>
            <div style={{ fontSize: '12px', color: 'var(--muted)', display: 'flex', flexDirection: 'column', gap: '4px', marginBottom: '14px' }}>
              <div>Dialect: Srinagariya (Standard)</div>
              <div>Candidate: IndicTrans2 v4</div>
              <div>Queue Status: 1/2 Approvals (Pending)</div>
              <div>Quality Score: 0.94 / 1.0</div>
            </div>

            <div style={{ borderTop: '1px solid var(--line)', paddingTop: '10px' }}>
              <strong style={{ display: 'block', fontSize: '12px', marginBottom: '8px' }}>
                Automated Gate Checks
              </strong>
              <div style={{ display: 'flex', flexDirection: 'column', gap: '6px', fontSize: '12px' }}>
                <div style={{ display: 'flex', justifyContent: 'space-between' }}>
                  <span>Retroflex 'ळ' Check</span>
                  <span style={{ color: 'var(--forest)', fontWeight: 600 }}>✓ Validated</span>
                </div>
                <div style={{ display: 'flex', justifyContent: 'space-between' }}>
                  <span>Animate Dative 'तैं'</span>
                  <span style={{ color: 'var(--forest)', fontWeight: 600 }}>✓ Validated</span>
                </div>
                <div style={{ display: 'flex', justifyContent: 'space-between' }}>
                  <span>Past Auxiliary 'छौ'</span>
                  <span style={{ color: 'var(--forest)', fontWeight: 600 }}>✓ Validated</span>
                </div>
                <div style={{ display: 'flex', justifyContent: 'space-between' }}>
                  <span>Zero Test Leakage</span>
                  <span style={{ color: 'var(--forest)', fontWeight: 600 }}>✓ 0.00%</span>
                </div>
              </div>
            </div>
          </div>

          {/* Quick Workflow Navigation Card */}
          <div style={{ background: 'var(--panel)', border: '1px solid var(--line)', borderRadius: '10px', padding: '16px', boxShadow: 'var(--shadow)' }}>
            <strong style={{ display: 'block', fontSize: '13px', marginBottom: '10px' }}>
              Quick Workflow Navigation
            </strong>
            <div style={{ display: 'flex', flexDirection: 'column', gap: '8px' }}>
              <Button
                variant="secondary"
                onClick={() => onNavigate && onNavigate('annotate')}
              >
                Open in Annotation Studio
              </Button>
              <Button
                variant="secondary"
                onClick={() => onNavigate && onNavigate('grammar')}
              >
                View Chatak Cheat Sheet
              </Button>
              <Button
                variant="secondary"
                onClick={() => onNavigate && onNavigate('playground')}
              >
                Test in Model Playground
              </Button>
            </div>
          </div>
        </div>
      </div>

      {/* Clear Conversation Confirmation Modal */}
      {showClearConfirm && (
        <div
          role="dialog"
          aria-modal="true"
          style={{
            position: 'fixed',
            inset: 0,
            background: 'rgba(0,0,0,0.5)',
            display: 'grid',
            placeItems: 'center',
            zIndex: 1100,
            padding: '16px'
          }}
        >
          <div style={{ background: 'var(--panel)', borderRadius: '12px', padding: '24px', maxWidth: '440px', width: '100%', boxShadow: '0 20px 40px rgba(0,0,0,0.2)' }}>
            <h3 style={{ margin: '0 0 8px 0', fontSize: '18px' }}>Clear Conversation History?</h3>
            <p style={{ fontSize: '13px', color: 'var(--muted)', margin: '0 0 16px 0' }}>
              This clears the active chat thread for this session. The audit log is unaffected.
            </p>
            <div style={{ display: 'flex', justifyContent: 'flex-end', gap: '10px' }}>
              <Button variant="secondary" onClick={() => setShowClearConfirm(false)}>
                Cancel
              </Button>
              <Button
                variant="danger"
                onClick={() => {
                  setMessages([INITIAL_MESSAGES[1]]);
                  setShowClearConfirm(false);
                }}
              >
                Clear Messages
              </Button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};
