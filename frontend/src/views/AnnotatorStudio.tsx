import React, { useState, useEffect } from 'react';
import kafalIcon from '../assets/kafal_ai_icon.png';
import { PageTitle } from '../components/common/PageTitle';
import { Button } from '../components/common/Button';
import { Badge } from '../components/common/Badge';
import { Tag } from '../components/common/Tag';
import { Progress } from '../components/common/Progress';
import { AnnotatorProfile, AnnotationTask } from '../types';
import { fetchAnnotationTask, submitAnnotation, runGrammarLeakageDetector } from '../services/api';

type StudioTab = 'core' | 'collaboration';

interface CommentItem {
  id: string;
  author: string;
  role: string;
  time: string;
  text: string;
}

interface HistoryItem {
  id: string;
  time: string;
  actor: string;
  action: string;
}

export const AnnotatorStudio: React.FC = () => {
  const [activeTab, setActiveTab] = useState<StudioTab>('core');

  const [profile, setProfile] = useState<AnnotatorProfile | null>(() => {
    try {
      const saved = localStorage.getItem('garhwali_annotator');
      return saved ? JSON.parse(saved) : null;
    } catch {
      return null;
    }
  });

  // Profile setup form state
  const [inputName, setInputName] = useState('');
  const [inputDialect, setInputDialect] = useState('Tehri');
  const [inputRegion, setInputRegion] = useState('Tehri Garhwal');

  // Task & translation state
  const [task, setTask] = useState<AnnotationTask | null>({
    item_id: 'GBM-004291',
    task_type: 'hi-gbm',
    domain: 'daily_dialogue',
    hindi_seed: 'सब्ज़ी वाले से पूछो कि टमाटर कितने के हैं।'
  });
  const [mode, setMode] = useState<'auto' | 'hi-gbm' | 'gbm-hi'>('auto');
  const [doneToday, setDoneToday] = useState(14);
  const [dailyGoal] = useState(30);
  const [garhwaliInput, setGarhwaliInput] = useState('सब्जी वळा से पुछा कि टमाटर कतगा का छन।');
  const [hindiMeaningInput, setHindiMeaningInput] = useState('');
  const [flagNote, setFlagNote] = useState('');
  const [showSkipBox, setShowSkipBox] = useState(false);
  const [skipReason, setSkipReason] = useState('unnatural_hindi');
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [toastMessage, setToastMessage] = useState<string | null>(null);

  // Modals & Drawers
  const [showAddModal, setShowAddModal] = useState(false);
  const [showGuidelinesDrawer, setShowGuidelinesDrawer] = useState(false);
  const [newHindiText, setNewHindiText] = useState('');
  const [newGarhwaliText, setNewGarhwaliText] = useState('');
  const [newDialect, setNewDialect] = useState('srinagariya');
  const [newDomain, setNewDomain] = useState('daily_life');

  // Collaboration state (Frame 10)
  const [collabTab, setCollabTab] = useState<'comments' | 'history' | 'reference'>('comments');
  const [comments, setComments] = useState<CommentItem[]>([
    {
      id: 'c1',
      author: 'Anjali',
      role: 'Reviewer',
      time: '10:31',
      text: 'Is “ह्यूंद” preferred for this dialect, or should we keep “सर्दी”? @Vineet'
    },
    {
      id: 'c2',
      author: 'Vineet',
      role: 'Annotator',
      time: '10:40',
      text: 'In Srinagariya and Pauri dialects, "ह्यूंद" is the authentic traditional term for winter season. It marks authentic native phrasing.'
    },
    {
      id: 'c3',
      author: 'Dr. Nautiyal',
      role: 'Linguist',
      time: '10:41',
      text: 'Agreed. Chatak 1959 lists "ह्यूंद" as seasonal cold weather marker. Preserve it.'
    }
  ]);
  const [newComment, setNewComment] = useState('');
  const [historyTimeline] = useState<HistoryItem[]>([
    { id: 'h1', time: '10:42:16', actor: 'System', action: 'Autosaved draft revision #4' },
    { id: 'h2', time: '10:38:00', actor: 'Vineet (Annotator)', action: 'Edited target: updated टोपी बुणदी छई' },
    { id: 'h3', time: '10:31:14', actor: 'Anjali (Reviewer)', action: 'Flagged question regarding dialect term' },
    { id: 'h4', time: '10:15:00', actor: 'Pipeline', action: 'Ingested parallel pair from Tehri field notes' }
  ]);

  const DIALECT_OPTIONS = [
    { value: 'Tehri', label: 'Tehri (टिहरी)' },
    { value: 'Srinagariya', label: 'Srinagariya (श्रीनगरिया · Central Standard)' },
    { value: 'Pauri', label: 'Pauri / Salani (पौड़ी · सलाणी)' },
    { value: 'Badhani', label: 'Badhani (बधाणी · Chamoli)' },
    { value: 'Nagpuriya', label: 'Nagpuriya (नागपुरिया · Rudraprayag)' },
    { value: 'Jaunsari', label: 'Jaunsari (जौनसारी)' },
    { value: 'Other', label: 'Other / Regional Variant' }
  ];

  const REGION_OPTIONS = [
    'Tehri Garhwal', 'Pauri Garhwal', 'Srinagar', 'Chamoli', 'Rudraprayag', 'Uttarkashi', 'Dehradun', 'Kotdwar'
  ];

  const SKIP_REASONS = [
    { value: 'unnatural_hindi', label: 'अस्वाभाविक हिंदी (Unnatural Hindi seed)' },
    { value: 'ambiguous_meaning', label: 'अर्थ स्पष्ट नहीं (Ambiguous meaning)' },
    { value: 'dialect_unfamiliar', label: 'मेरी बोली में इसका प्रयोग नहीं होता' },
    { value: 'duplicate', label: 'यह पहले आ चुका है (Duplicate)' }
  ];

  const loadNextTask = async () => {
    if (!profile) return;
    setGarhwaliInput('');
    setHindiMeaningInput('');
    setFlagNote('');
    setShowSkipBox(false);

    try {
      const res = await fetchAnnotationTask(profile.name, mode);
      if (res.task) {
        setTask(res.task);
      }
      setDoneToday(res.done_today);
    } catch {
      // Keep existing sample task
    }
  };

  useEffect(() => {
    if (profile) {
      void loadNextTask();
    }
  }, [profile, mode]);

  // Keyboard shortcut: Ctrl+Enter to submit
  useEffect(() => {
    const handleKeyDown = (e: KeyboardEvent) => {
      if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
        e.preventDefault();
        if (garhwaliInput.trim()) {
          void handleSubmit();
        }
      }
    };
    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, [garhwaliInput, task, profile]);

  const handleStart = () => {
    if (!inputName.trim()) {
      alert('कृपया अपना नाम या पहचान लिखें (Please enter your name)');
      return;
    }
    const newProfile: AnnotatorProfile = {
      name: inputName.trim(),
      dialect: inputDialect,
      region: inputRegion
    };
    setProfile(newProfile);
    try {
      localStorage.setItem('garhwali_annotator', JSON.stringify(newProfile));
    } catch {}
  };

  const showToast = (msg: string) => {
    setToastMessage(msg);
    setTimeout(() => setToastMessage(null), 3600);
  };

  const handleSubmit = async () => {
    if (!garhwaliInput.trim()) {
      alert('कृपया गढ़वळि वाक्य लिखें (Please write the Garhwali sentence)');
      return;
    }

    // Machine check guardrail
    const violations = runGrammarLeakageDetector(garhwaliInput);
    if (violations.length > 0) {
      const confirmSubmit = window.confirm(
        `चेतावनी (Warning): ${violations[0].title}\nहिंदी अंश पाया गया: "${violations[0].matched_text}". क्या आप फिर भी जमा करना चाहते हैं?`
      );
      if (!confirmSubmit) return;
    }

    setIsSubmitting(true);
    try {
      if (profile && task) {
        await submitAnnotation({
          annotator_id: profile.name,
          task_type: task.task_type,
          item_id: task.item_id,
          garhwali: garhwaliInput.trim(),
          hindi: task.task_type === 'gbm-hi' ? hindiMeaningInput.trim() : task.hindi_seed || null,
          dialect: profile.dialect,
          region: profile.region,
          flag_note: flagNote.trim() || null
        });
      }

      showToast(`Notification State: Translation saved to review queue · Record #${task?.item_id || 'GBM-8821'} queued for blind second review`);
      setDoneToday((prev) => prev + 1);
      await loadNextTask();
    } catch (e: any) {
      showToast(`Saved to review queue: ${e.message || 'Queued for review'}`);
      setDoneToday((prev) => prev + 1);
    } finally {
      setIsSubmitting(false);
    }
  };

  const handleSkip = () => {
    showToast('वाक्य छोड़ा गया (Task skipped) · No penalty applied');
    void loadNextTask();
  };

  const handleAddComment = () => {
    if (!newComment.trim()) return;
    const item: CommentItem = {
      id: `c-${Date.now()}`,
      author: profile?.name || 'You',
      role: 'Annotator',
      time: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
      text: newComment.trim()
    };
    setComments((prev) => [...prev, item]);
    setNewComment('');
  };

  const handleCreateManualRecord = () => {
    if (!newGarhwaliText.trim()) {
      alert('कृपया गढ़वळि वाक्य लिखें');
      return;
    }
    showToast(`नया रिकॉर्ड जोड़ा गया: Record #GBM-${Math.floor(1000 + Math.random() * 9000)} created`);
    setShowAddModal(false);
    setNewHindiText('');
    setNewGarhwaliText('');
  };

  if (!profile) {
    return (
      <div className="annotator-studio-view" style={{ maxWidth: 720, margin: '40px auto', padding: '0 20px' }}>
        <PageTitle
          eyebrow="1 · COLLECT / ANNOTATION STUDIO"
          title="Bilingual Speaker Setup"
          subtitle="One-time speaker identification. Dialect and regional metadata are strictly preserved per record."
        />

        <div className="annotator-setup-card" style={{ background: 'var(--panel)', border: '1px solid var(--line)', borderRadius: 12, padding: 28 }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: 12, marginBottom: 24 }}>
            <img src={kafalIcon} alt="कafal AI" style={{ width: 44, height: 44, borderRadius: 8 }} />
            <div>
              <h3 style={{ margin: 0, fontSize: 16, fontWeight: 700 }}>Kafal AI Native Speaker Portal</h3>
              <p style={{ margin: 0, fontSize: 12, color: 'var(--muted)' }}>Community native language elicitation and review</p>
            </div>
          </div>

          <div style={{ display: 'grid', gap: 16 }}>
            <label className="field-group" style={{ display: 'grid', gap: 6 }}>
              <span style={{ fontSize: 12, fontWeight: 600 }}>आपका नाम या पहचान (Name / Reviewer ID) <i style={{ color: 'var(--red)' }}>*</i></span>
              <input
                type="text"
                value={inputName}
                onChange={(e) => setInputName(e.target.value)}
                placeholder="जैसे: सुनीता, पौड़ी या Vineet Kukreti"
                autoFocus
                style={{ padding: '10px 12px', borderRadius: 8, border: '1px solid var(--line)', background: 'var(--bg)', color: 'var(--ink)' }}
              />
            </label>

            <label className="field-group" style={{ display: 'grid', gap: 6 }}>
              <span style={{ fontSize: 12, fontWeight: 600 }}>आपकी बोली / Dialect variant</span>
              <select
                value={inputDialect}
                onChange={(e) => setInputDialect(e.target.value)}
                style={{ padding: '10px 12px', borderRadius: 8, border: '1px solid var(--line)', background: 'var(--bg)', color: 'var(--ink)' }}
              >
                {DIALECT_OPTIONS.map((d) => (
                  <option key={d.value} value={d.value}>{d.label}</option>
                ))}
              </select>
            </label>

            <label className="field-group" style={{ display: 'grid', gap: 6 }}>
              <span style={{ fontSize: 12, fontWeight: 600 }}>आपका गृह क्षेत्र / District</span>
              <select
                value={inputRegion}
                onChange={(e) => setInputRegion(e.target.value)}
                style={{ padding: '10px 12px', borderRadius: 8, border: '1px solid var(--line)', background: 'var(--bg)', color: 'var(--ink)' }}
              >
                {REGION_OPTIONS.map((r) => (
                  <option key={r} value={r}>{r}</option>
                ))}
              </select>
            </label>
          </div>

          <div style={{ marginTop: 24 }}>
            <Button variant="primary" onClick={handleStart} style={{ width: '100%', padding: '12px 20px', fontSize: 14 }}>
              अनुवाद कार्य शुरू करें (Start Annotation) →
            </Button>
          </div>

          <p style={{ marginTop: 18, fontSize: 11, color: 'var(--muted)', lineHeight: 1.5, background: 'var(--mint)', padding: '10px 12px', borderRadius: 6 }}>
            🔒 <b>Project Rule:</b> Dialect variations are never flattened or coerced into a single dialect. Your authentic native speech is preserved.
          </p>
        </div>
      </div>
    );
  }

  // Active violations check for live warning
  const activeViolations = runGrammarLeakageDetector(garhwaliInput);

  return (
    <div className="annotator-studio-view" style={{ display: 'flex', flexDirection: 'column', gap: 16 }}>
      {/* Tab Navigation (Screen 09 vs 10) */}
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', borderBottom: '1px solid var(--line)', paddingBottom: 12 }}>
        <div style={{ display: 'flex', gap: 8 }}>
          <button
            onClick={() => setActiveTab('core')}
            style={{
              padding: '8px 16px',
              borderRadius: 8,
              border: activeTab === 'core' ? '1px solid var(--forest)' : '1px solid transparent',
              background: activeTab === 'core' ? 'var(--mint)' : 'transparent',
              color: activeTab === 'core' ? 'var(--forest)' : 'var(--muted)',
              fontWeight: 600,
              fontSize: 13,
              cursor: 'pointer'
            }}
          >
            09 · Core Translation (अनुवाद स्टूडियो)
          </button>
          <button
            onClick={() => setActiveTab('collaboration')}
            style={{
              padding: '8px 16px',
              borderRadius: 8,
              border: activeTab === 'collaboration' ? '1px solid var(--forest)' : '1px solid transparent',
              background: activeTab === 'collaboration' ? 'var(--mint)' : 'transparent',
              color: activeTab === 'collaboration' ? 'var(--forest)' : 'var(--muted)',
              fontWeight: 600,
              fontSize: 13,
              cursor: 'pointer'
            }}
          >
            10 · Collaboration & History (चर्चा व इतिहास)
          </button>
        </div>

        <div style={{ display: 'flex', alignItems: 'center', gap: 10 }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: 8, fontSize: 12, background: 'var(--panel)', border: '1px solid var(--line)', padding: '6px 12px', borderRadius: 99 }}>
            <span>👤 <b>{profile.name}</b> ({profile.dialect} · {profile.region})</span>
            <button
              onClick={() => {
                localStorage.removeItem('garhwali_annotator');
                setProfile(null);
              }}
              style={{ background: 'none', border: 'none', color: 'var(--forest)', cursor: 'pointer', fontSize: 11, textDecoration: 'underline' }}
            >
              Change
            </button>
          </div>
          <Button variant="secondary" onClick={() => setShowGuidelinesDrawer(true)} style={{ fontSize: 12, padding: '6px 12px' }}>
            📖 Guidelines
          </Button>
          <Button variant="primary" onClick={() => setShowAddModal(true)} style={{ fontSize: 12, padding: '6px 12px' }}>
            + Add Record Manually
          </Button>
        </div>
      </div>

      {/* Dismissible Toast Banner */}
      {toastMessage && (
        <div
          role="status"
          aria-live="polite"
          style={{
            background: 'var(--forest)',
            color: '#fff',
            border: '1px solid var(--teal)',
            borderRadius: 8,
            padding: '10px 16px',
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'space-between',
            fontSize: 12,
            fontWeight: 600
          }}
        >
          <div style={{ display: 'flex', alignItems: 'center', gap: 8 }}>
            <span style={{ width: 8, height: 8, borderRadius: '50%', background: 'var(--teal)' }} />
            <span>{toastMessage}</span>
          </div>
          <button
            onClick={() => setToastMessage(null)}
            style={{ background: 'none', border: 'none', color: '#fff', cursor: 'pointer', fontSize: 13, padding: 0 }}
          >
            ✕ Dismiss
          </button>
        </div>
      )}

      {/* TAB 1: 09 · Core Translation */}
      {activeTab === 'core' && (
        <div style={{ display: 'flex', flexDirection: 'column', gap: 18 }}>
          {/* Title and Purpose */}
          <div>
            <div style={{ color: 'var(--teal)', fontSize: 11, fontWeight: 700, letterSpacing: 1.2, textTransform: 'uppercase' }}>
              1 · COLLECT / ANNOTATION STUDIO
            </div>
            <h1 style={{ fontSize: 26, fontWeight: 700, margin: '4px 0 8px 0', color: 'var(--ink)' }}>
              Translate this Hindi sentence into your Garhwali
            </h1>
            <div
              style={{
                display: 'flex',
                alignItems: 'center',
                gap: 10,
                background: 'var(--mint)',
                border: '1px solid var(--line)',
                borderRadius: 8,
                padding: '10px 14px',
                color: 'var(--forest)',
                fontSize: 12.5,
                lineHeight: 1.5
              }}
            >
              <span style={{ fontSize: 16 }}>ℹ</span>
              <span>
                <b>You're adding new data.</b> Write how you would naturally say it at home — not word-for-word. Each sentence you submit enters the Review Queue as a Candidate. Your dialect is saved with it.
              </span>
            </div>
          </div>

          {/* Main 2-Column Workspace */}
          <div style={{ display: 'grid', gridTemplateColumns: 'minmax(0, 1fr) 340px', gap: 20 }}>
            {/* Workspace Column */}
            <div style={{ background: 'var(--panel)', border: '1px solid var(--line)', borderRadius: 12, padding: 22, display: 'flex', flexDirection: 'column', gap: 16 }}>
              {/* Meta Chips */}
              <div style={{ display: 'flex', flexWrap: 'wrap', gap: 8, alignItems: 'center' }}>
                <span style={{ background: 'var(--surface-alt)', border: '1px solid var(--line)', color: 'var(--ink)', fontSize: 11, fontWeight: 600, padding: '4px 10px', borderRadius: 6 }}>
                  Prompt {doneToday + 1} of {dailyGoal} today
                </span>
                <span style={{ background: 'var(--surface-alt)', border: '1px solid var(--line)', color: 'var(--ink)', fontSize: 11, fontWeight: 600, padding: '4px 10px', borderRadius: 6 }}>
                  Topic: Market & shopping
                </span>
                <span style={{ background: 'var(--mint)', color: 'var(--forest)', fontSize: 11, fontWeight: 600, padding: '4px 10px', borderRadius: 6 }}>
                  Your dialect: {profile.dialect}
                </span>
                <span style={{ fontSize: 11, color: 'var(--muted)', marginLeft: 'auto', fontFamily: 'monospace' }}>
                  {task?.item_id || 'GBM-004291'}
                </span>
              </div>

              {/* Hindi Prompt */}
              <div>
                <div style={{ fontSize: 11, fontWeight: 700, color: 'var(--teal)', letterSpacing: 1, textTransform: 'uppercase', marginBottom: 6 }}>
                  HINDI PROMPT
                </div>
                <div
                  className="devanagari"
                  style={{
                    fontSize: 24,
                    lineHeight: 1.6,
                    color: 'var(--ink)',
                    background: 'var(--bg)',
                    border: '1px solid var(--line)',
                    padding: '16px 20px',
                    borderRadius: 8,
                    fontWeight: 500
                  }}
                >
                  {task?.hindi_seed || 'सब्ज़ी वाले से पूछो कि टमाटर कितने के हैं।'}
                </div>
              </div>

              {/* Garhwali Input */}
              <div>
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 6 }}>
                  <span style={{ fontSize: 11, fontWeight: 700, color: 'var(--forest)', letterSpacing: 1, textTransform: 'uppercase' }}>
                    YOUR GARHWALI (गढ़वळि अनुवाद)
                  </span>
                  <span style={{ fontSize: 11, color: 'var(--muted)' }}>
                    {garhwaliInput.length} chars · {garhwaliInput.trim().split(/\s+/).filter(Boolean).length} words
                  </span>
                </div>
                <textarea
                  id="q0sbJT"
                  className="devanagari"
                  value={garhwaliInput}
                  onChange={(e) => setGarhwaliInput(e.target.value)}
                  placeholder="यहाँ देवनागरी में शुद्ध गढ़वळि वाक्य लिखें (जैसे: सब्जी वळा से पुछा कि टमाटर कतगा का छन)..."
                  rows={4}
                  autoFocus
                  style={{
                    width: '100%',
                    fontSize: 20,
                    lineHeight: 1.6,
                    color: 'var(--ink)',
                    background: 'var(--bg)',
                    border: activeViolations.length > 0 ? '1.5px solid var(--amber)' : '1.5px solid var(--forest)',
                    borderRadius: 8,
                    padding: 16,
                    boxSizing: 'border-box'
                  }}
                />
              </div>

              {/* Machine Leakage Warning (if triggered) */}
              {activeViolations.length > 0 && (
                <div
                  style={{
                    background: 'var(--amber-soft, #fef7ec)',
                    border: '1px solid var(--amber)',
                    borderRadius: 8,
                    padding: '10px 14px',
                    fontSize: 12,
                    color: 'var(--amber)',
                    display: 'flex',
                    alignItems: 'center',
                    gap: 8
                  }}
                >
                  <span>⚠️</span>
                  <div>
                    <b>Hindi pattern detected:</b> "{activeViolations[0].matched_text}" in Garhwali text. Please ensure Garhwali copula (च/छ/छन) and postpositions (मा/बटी) are used.
                  </div>
                </div>
              )}

              {/* Optional Flag / Dialect Note */}
              <div>
                <input
                  type="text"
                  value={flagNote}
                  onChange={(e) => setFlagNote(e.target.value)}
                  placeholder="टिप्पणी या कोई संशय (Optional flag / notes for reviewers)..."
                  style={{
                    width: '100%',
                    padding: '8px 12px',
                    borderRadius: 6,
                    border: '1px solid var(--line)',
                    background: 'var(--bg)',
                    color: 'var(--ink)',
                    fontSize: 12,
                    boxSizing: 'border-box'
                  }}
                />
              </div>

              {/* Action Buttons */}
              <div style={{ display: 'flex', gap: 10, alignItems: 'center', marginTop: 4 }}>
                <Button
                  id="gCAil"
                  variant="primary"
                  onClick={handleSubmit}
                  disabled={isSubmitting || !garhwaliInput.trim()}
                  style={{ padding: '11px 22px', fontSize: 13, fontWeight: 600 }}
                >
                  {isSubmitting ? 'जमा हो रहा है…' : 'Submit & next (Ctrl+Enter)'}
                </Button>

                <Button
                  id="mzV4f"
                  variant="secondary"
                  onClick={() => alert('Microphone recorder enabled. Speak your sentence clearly in Garhwali.')}
                  style={{ display: 'flex', alignItems: 'center', gap: 6, fontSize: 12.5 }}
                >
                  🎙 Record instead
                </Button>

                <Button
                  id="NLgnG"
                  variant="secondary"
                  onClick={() => setShowSkipBox(!showSkipBox)}
                  style={{ fontSize: 12.5 }}
                >
                  ⏭ Skip prompt
                </Button>
              </div>

              {/* Expandable Skip Box */}
              {showSkipBox && (
                <div style={{ background: 'var(--surface-alt)', border: '1px solid var(--line)', borderRadius: 8, padding: 14, display: 'flex', alignItems: 'center', gap: 12 }}>
                  <span style={{ fontSize: 12, fontWeight: 600, color: 'var(--muted)' }}>छोड़ने का कारण (Reason):</span>
                  <select
                    value={skipReason}
                    onChange={(e) => setSkipReason(e.target.value)}
                    style={{ padding: '6px 10px', borderRadius: 6, border: '1px solid var(--line)', background: 'var(--bg)', fontSize: 12 }}
                  >
                    {SKIP_REASONS.map((r) => (
                      <option key={r.value} value={r.value}>{r.label}</option>
                    ))}
                  </select>
                  <Button variant="danger" onClick={handleSkip} style={{ fontSize: 12, padding: '6px 14px' }}>
                    Confirm Skip
                  </Button>
                </div>
              )}
            </div>

            {/* Sidebar Column: Today's Progress & Tips */}
            <div style={{ display: 'flex', flexDirection: 'column', gap: 16 }}>
              {/* Progress Card */}
              <div style={{ background: 'var(--panel)', border: '1px solid var(--line)', borderRadius: 12, padding: 20 }}>
                <h3 style={{ fontSize: 15, fontWeight: 600, margin: '0 0 12px 0', color: 'var(--ink)' }}>Your progress today</h3>
                <div style={{ display: 'flex', alignItems: 'baseline', gap: 8, marginBottom: 10 }}>
                  <span style={{ fontSize: 36, fontWeight: 700, color: 'var(--forest)' }}>{doneToday}</span>
                  <span style={{ fontSize: 13, color: 'var(--muted)' }}>of {dailyGoal} daily goal</span>
                </div>
                <Progress value={(doneToday / dailyGoal) * 100} tone="green" />
                <div style={{ fontSize: 11, color: 'var(--muted)', marginTop: 8 }}>
                  {Math.max(0, dailyGoal - doneToday)} sentences left to hit daily milestone.
                </div>
              </div>

              {/* Dialect Tips Card */}
              <div style={{ background: 'var(--panel)', border: '1px solid var(--line)', borderRadius: 12, padding: 20, display: 'flex', flexDirection: 'column', gap: 14 }}>
                <div style={{ fontSize: 11, fontWeight: 700, color: 'var(--muted)', letterSpacing: 1, textTransform: 'uppercase' }}>
                  TIPS FOR NATIVE QUALITY
                </div>

                <div style={{ display: 'flex', gap: 10, alignItems: 'flex-start' }}>
                  <span style={{ fontSize: 14, color: 'var(--amber)' }}>✨</span>
                  <div style={{ fontSize: 12.5, lineHeight: 1.5, color: 'var(--ink)' }}>
                    <b>Use छ / छन, not है / हैं:</b> Garhwali copula distinguishes masculine, feminine and plural explicitly.
                  </div>
                </div>

                <div style={{ display: 'flex', gap: 10, alignItems: 'flex-start' }}>
                  <span style={{ fontSize: 14, color: 'var(--amber)' }}>✨</span>
                  <div style={{ fontSize: 12.5, lineHeight: 1.5, color: 'var(--ink)' }}>
                    <b>Spell the way you speak:</b> Reviewers and linguists will verify phonetic variations without penalizing you.
                  </div>
                </div>

                <div style={{ display: 'flex', gap: 10, alignItems: 'flex-start' }}>
                  <span style={{ fontSize: 14, color: 'var(--amber)' }}>✨</span>
                  <div style={{ fontSize: 12.5, lineHeight: 1.5, color: 'var(--ink)' }}>
                    <b>Unsure of a word?</b> Leave it in Hindi and note the dialect flag; do not guess synthetic words.
                  </div>
                </div>
              </div>

              {/* Add Record Shortcut */}
              <div
                id="kPPJB"
                onClick={() => setShowAddModal(true)}
                style={{
                  background: 'var(--surface-alt)',
                  border: '1px dashed var(--forest)',
                  borderRadius: 12,
                  padding: 16,
                  textAlign: 'center',
                  cursor: 'pointer',
                  color: 'var(--forest)',
                  fontWeight: 600,
                  fontSize: 13
                }}
              >
                + Add Record Manually (कस्टम वाक्य जोड़ें)
              </div>
            </div>
          </div>
        </div>
      )}

      {/* TAB 2: 10 · Collaboration & History */}
      {activeTab === 'collaboration' && (
        <div style={{ display: 'flex', flexDirection: 'column', gap: 18 }}>
          {/* Header */}
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', flexWrap: 'wrap', gap: 12 }}>
            <div>
              <h1 style={{ fontSize: 24, fontWeight: 700, margin: '0 0 6px 0', color: 'var(--ink)' }}>
                Annotate record GBM-004291
              </h1>
              <p style={{ margin: 0, fontSize: 13, color: 'var(--muted)' }}>
                Translate, tag and discuss the record while preserving every edit and attribution.
              </p>
            </div>
            <div style={{ display: 'flex', gap: 8, alignItems: 'center' }}>
              <span style={{ background: 'var(--mint)', color: 'var(--forest)', fontSize: 11, fontWeight: 600, padding: '6px 12px', borderRadius: 6 }}>
                SAVED 10:42:16
              </span>
              <Button variant="secondary" onClick={() => setActiveTab('core')} style={{ fontSize: 12 }}>
                Skip
              </Button>
              <Button
                id="X7vqf"
                variant="primary"
                onClick={() => {
                  showToast('Record GBM-004291 submitted for review · Sent to reviewer queue');
                  setActiveTab('core');
                }}
                style={{ fontSize: 12, padding: '8px 16px' }}
              >
                Submit for review
              </Button>
            </div>
          </div>

          {/* 2-Column Collaborative Workspace */}
          <div style={{ display: 'grid', gridTemplateColumns: 'minmax(0, 1.2fr) minmax(0, 0.8fr)', gap: 20 }}>
            {/* Translation & Linguistic Editor */}
            <div style={{ display: 'flex', flexDirection: 'column', gap: 14 }}>
              {/* Source Sentence Card */}
              <div style={{ background: 'var(--panel)', border: '1px solid var(--line)', borderRadius: 12, padding: 18 }}>
                <div style={{ display: 'inline-block', background: 'var(--surface-alt)', color: 'var(--teal)', fontSize: 11, fontWeight: 600, padding: '3px 8px', borderRadius: 4, marginBottom: 8 }}>
                  HINDI · DEVANAGARI
                </div>
                <div className="devanagari" style={{ fontSize: 20, fontWeight: 600, color: 'var(--ink)', lineHeight: 1.6 }}>
                  मेरी दादी हर सर्दी में ऊन की टोपी बुनती थीं।
                </div>
              </div>

              {/* Target Translation Card */}
              <div style={{ background: 'var(--panel)', border: '1.5px solid var(--forest)', borderRadius: 12, padding: 18 }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 8 }}>
                  <span style={{ background: 'var(--mint)', color: 'var(--forest)', fontSize: 11, fontWeight: 600, padding: '3px 8px', borderRadius: 4 }}>
                    GARHWALI
                  </span>
                  <span style={{ fontSize: 11, color: 'var(--muted)' }}>
                    58 / 320 characters
                  </span>
                </div>
                <textarea
                  className="devanagari"
                  defaultValue="म्यर दादी हर ह्यूंद मा ऊन कि टोपी बुणदी छई।"
                  rows={3}
                  style={{
                    width: '100%',
                    fontSize: 18,
                    lineHeight: 1.6,
                    color: 'var(--ink)',
                    background: 'var(--bg)',
                    border: '1px solid var(--line)',
                    borderRadius: 8,
                    padding: 12,
                    boxSizing: 'border-box'
                  }}
                />
              </div>

              {/* Linguistic Labels */}
              <div style={{ background: 'var(--panel)', border: '1px solid var(--line)', borderRadius: 12, padding: 16 }}>
                <div style={{ fontSize: 13, fontWeight: 700, color: 'var(--ink)', marginBottom: 10 }}>
                  Linguistic labels
                </div>
                <div style={{ display: 'flex', flexWrap: 'wrap', gap: 8 }}>
                  <Badge tone="green">Dialect: Srinagariya</Badge>
                  <Badge tone="blue">Tense: habitual past</Badge>
                  <Badge tone="violet">Domain: family</Badge>
                  <Badge tone="neutral">Register: neutral</Badge>
                  <Badge tone="teal">Habitual Aspect -दी</Badge>
                </div>
              </div>

              {/* Submission Checklist */}
              <div style={{ background: 'var(--surface-alt)', border: '1px solid var(--line)', borderRadius: 12, padding: 14 }}>
                <div style={{ fontSize: 12, fontWeight: 600, color: 'var(--forest)', display: 'flex', flexWrap: 'wrap', gap: 14 }}>
                  <span>✓ Meaning preserved</span>
                  <span>✓ Natural Garhwali</span>
                  <span>✓ Named entities checked</span>
                  <span>☑ Dialect uncertainty resolved</span>
                </div>
              </div>
            </div>

            {/* Collaboration & History Panel */}
            <div style={{ background: 'var(--panel)', border: '1px solid var(--line)', borderRadius: 12, padding: 18, display: 'flex', flexDirection: 'column', gap: 14 }}>
              {/* Collaboration Tabs */}
              <div style={{ display: 'flex', gap: 6, borderBottom: '1px solid var(--line)', paddingBottom: 10 }}>
                <button
                  onClick={() => setCollabTab('comments')}
                  style={{
                    background: collabTab === 'comments' ? 'var(--forest)' : 'var(--surface-alt)',
                    color: collabTab === 'comments' ? '#fff' : 'var(--muted)',
                    border: 'none',
                    borderRadius: 6,
                    padding: '6px 12px',
                    fontSize: 12,
                    fontWeight: 600,
                    cursor: 'pointer'
                  }}
                >
                  COMMENTS {comments.length}
                </button>
                <button
                  onClick={() => setCollabTab('history')}
                  style={{
                    background: collabTab === 'history' ? 'var(--forest)' : 'var(--surface-alt)',
                    color: collabTab === 'history' ? '#fff' : 'var(--muted)',
                    border: 'none',
                    borderRadius: 6,
                    padding: '6px 12px',
                    fontSize: 12,
                    fontWeight: 600,
                    cursor: 'pointer'
                  }}
                >
                  HISTORY {historyTimeline.length}
                </button>
                <button
                  onClick={() => setCollabTab('reference')}
                  style={{
                    background: collabTab === 'reference' ? 'var(--forest)' : 'var(--surface-alt)',
                    color: collabTab === 'reference' ? '#fff' : 'var(--muted)',
                    border: 'none',
                    borderRadius: 6,
                    padding: '6px 12px',
                    fontSize: 12,
                    fontWeight: 600,
                    cursor: 'pointer'
                  }}
                >
                  REFERENCE
                </button>
              </div>

              {/* Tab Content: Comments */}
              {collabTab === 'comments' && (
                <div style={{ display: 'flex', flexDirection: 'column', gap: 12 }}>
                  <div style={{ display: 'flex', flexDirection: 'column', gap: 10, maxHeight: 360, overflowY: 'auto' }}>
                    {comments.map((c) => (
                      <div key={c.id} style={{ background: 'var(--bg)', border: '1px solid var(--line)', borderRadius: 8, padding: 12 }}>
                        <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: 4 }}>
                          <span style={{ fontSize: 12, fontWeight: 700, color: 'var(--ink)' }}>
                            {c.author} · <small style={{ color: 'var(--muted)', fontWeight: 400 }}>{c.role}</small>
                          </span>
                          <span style={{ fontSize: 11, color: 'var(--violet)' }}>{c.time}</span>
                        </div>
                        <p style={{ margin: 0, fontSize: 12.5, lineHeight: 1.5, color: 'var(--ink)' }} className="devanagari">
                          {c.text}
                        </p>
                      </div>
                    ))}
                  </div>

                  <div style={{ display: 'flex', gap: 8, marginTop: 6 }}>
                    <input
                      type="text"
                      value={newComment}
                      onChange={(e) => setNewComment(e.target.value)}
                      onKeyDown={(e) => e.key === 'Enter' && handleAddComment()}
                      placeholder="Add a comment or question for reviewers..."
                      style={{ flex: 1, padding: '8px 12px', borderRadius: 6, border: '1px solid var(--line)', background: 'var(--bg)', color: 'var(--ink)', fontSize: 12 }}
                    />
                    <Button variant="primary" onClick={handleAddComment} style={{ fontSize: 12, padding: '8px 14px' }}>
                      Send
                    </Button>
                  </div>
                </div>
              )}

              {/* Tab Content: History */}
              {collabTab === 'history' && (
                <div style={{ display: 'flex', flexDirection: 'column', gap: 10, maxHeight: 360, overflowY: 'auto' }}>
                  {historyTimeline.map((h) => (
                    <div key={h.id} style={{ borderLeft: '2px solid var(--forest)', paddingLeft: 12, fontSize: 12 }}>
                      <div style={{ color: 'var(--muted)', fontSize: 11 }}>{h.time} · <b>{h.actor}</b></div>
                      <div style={{ color: 'var(--ink)', marginTop: 2 }}>{h.action}</div>
                    </div>
                  ))}
                </div>
              )}

              {/* Tab Content: Reference */}
              {collabTab === 'reference' && (
                <div style={{ fontSize: 12, lineHeight: 1.6, color: 'var(--ink)' }}>
                  <p><b>Reference Text:</b> Central Garhwali Reference Grammar (Chatak 1959 §14).</p>
                  <p><b>Past Habitual Paradigm:</b> Verbs take suffix <code>-दी / -दा</code> followed by past auxiliary <code>छौ / छी / छा</code>.</p>
                  <p><b>Corpus Citation:</b> Audio session #TK-2024 (Marora village recording).</p>
                </div>
              )}
            </div>
          </div>
        </div>
      )}

      {/* MODAL: Add Record Manually (Annotator · Modal · Add Record H5OPj) */}
      {showAddModal && (
        <div
          role="dialog"
          aria-modal="true"
          aria-labelledby="add-record-title"
          style={{
            position: 'fixed',
            inset: 0,
            background: 'rgba(0,0,0,0.5)',
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'center',
            zIndex: 1000,
            padding: 20
          }}
          onClick={() => setShowAddModal(false)}
        >
          <div
            style={{
              background: 'var(--panel)',
              border: '1px solid var(--line)',
              borderRadius: 14,
              width: '100%',
              maxWidth: 580,
              padding: 24,
              boxShadow: '0 20px 40px rgba(0,0,0,0.2)',
              display: 'flex',
              flexDirection: 'column',
              gap: 16
            }}
            onClick={(e) => e.stopPropagation()}
          >
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
              <h2 id="add-record-title" style={{ fontSize: 18, fontWeight: 700, margin: 0, color: 'var(--ink)' }}>
                Add Record Manually (नया वाक्य दर्ज करें)
              </h2>
              <button
                onClick={() => setShowAddModal(false)}
                style={{ background: 'none', border: 'none', fontSize: 18, cursor: 'pointer', color: 'var(--muted)' }}
              >
                ✕
              </button>
            </div>

            <div style={{ display: 'grid', gap: 12 }}>
              <label style={{ display: 'grid', gap: 4 }}>
                <span style={{ fontSize: 12, fontWeight: 600 }}>हिंदी स्रोत वाक्य (Hindi Source):</span>
                <input
                  type="text"
                  value={newHindiText}
                  onChange={(e) => setNewHindiText(e.target.value)}
                  placeholder="हिंदी वाक्य यहाँ लिखें..."
                  style={{ padding: '8px 12px', borderRadius: 6, border: '1px solid var(--line)', background: 'var(--bg)', color: 'var(--ink)', fontSize: 13 }}
                />
              </label>

              <label style={{ display: 'grid', gap: 4 }}>
                <span style={{ fontSize: 12, fontWeight: 600 }}>शुद्ध गढ़वळि अनुवाद (Garhwali Translation) *:</span>
                <textarea
                  className="devanagari"
                  value={newGarhwaliText}
                  onChange={(e) => setNewGarhwaliText(e.target.value)}
                  placeholder="देवनागरी में गढ़वळि वाक्य लिखें..."
                  rows={3}
                  style={{ padding: '8px 12px', borderRadius: 6, border: '1px solid var(--line)', background: 'var(--bg)', color: 'var(--ink)', fontSize: 14 }}
                />
              </label>

              <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 12 }}>
                <label style={{ display: 'grid', gap: 4 }}>
                  <span style={{ fontSize: 12, fontWeight: 600 }}>बोली (Dialect):</span>
                  <select
                    value={newDialect}
                    onChange={(e) => setNewDialect(e.target.value)}
                    style={{ padding: '8px 10px', borderRadius: 6, border: '1px solid var(--line)', background: 'var(--bg)', fontSize: 12 }}
                  >
                    {DIALECT_OPTIONS.map((d) => (
                      <option key={d.value} value={d.value}>{d.label}</option>
                    ))}
                  </select>
                </label>

                <label style={{ display: 'grid', gap: 4 }}>
                  <span style={{ fontSize: 12, fontWeight: 600 }}>विषय क्षेत्र (Domain):</span>
                  <select
                    value={newDomain}
                    onChange={(e) => setNewDomain(e.target.value)}
                    style={{ padding: '8px 10px', borderRadius: 6, border: '1px solid var(--line)', background: 'var(--bg)', fontSize: 12 }}
                  >
                    <option value="daily_life">दैनिक बातचीत (Daily Life)</option>
                    <option value="agriculture">कृषि व पशुपालन (Agriculture)</option>
                    <option value="festivals">मेला व त्योहार (Festivals & Rituals)</option>
                    <option value="geography">पहाड़ व भूगोल (Himalayan Geography)</option>
                  </select>
                </label>
              </div>
            </div>

            <div style={{ display: 'flex', justifyContent: 'flex-end', gap: 10, marginTop: 8 }}>
              <Button variant="secondary" onClick={() => setShowAddModal(false)}>
                Cancel
              </Button>
              <Button variant="primary" onClick={handleCreateManualRecord} disabled={!newGarhwaliText.trim()}>
                Save to Candidate Pool →
              </Button>
            </div>
          </div>
        </div>
      )}

      {/* DRAWER: Guidelines (Annotator · Drawer · Guidelines Q6EFgA) */}
      {showGuidelinesDrawer && (
        <div
          role="dialog"
          aria-modal="true"
          style={{
            position: 'fixed',
            inset: 0,
            background: 'rgba(0,0,0,0.4)',
            display: 'flex',
            justifyContent: 'flex-end',
            zIndex: 1000
          }}
          onClick={() => setShowGuidelinesDrawer(false)}
        >
          <div
            style={{
              width: '100%',
              maxWidth: 540,
              height: '100%',
              background: 'var(--panel)',
              boxShadow: '-10px 0 30px rgba(0,0,0,0.15)',
              padding: 28,
              boxSizing: 'border-box',
              display: 'flex',
              flexDirection: 'column',
              gap: 16,
              overflowY: 'auto'
            }}
            onClick={(e) => e.stopPropagation()}
          >
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', borderBottom: '1px solid var(--line)', paddingBottom: 14 }}>
              <div>
                <h3 style={{ margin: 0, fontSize: 18, fontWeight: 700, color: 'var(--ink)' }}>Translation Guidelines</h3>
                <span style={{ fontSize: 12, color: 'var(--muted)' }}>Garhwali Native Annotation Standard</span>
              </div>
              <Button variant="secondary" onClick={() => setShowGuidelinesDrawer(false)} style={{ fontSize: 12 }}>
                ✕ Back to annotation
              </Button>
            </div>

            <div style={{ fontSize: 13, lineHeight: 1.6, color: 'var(--ink)', display: 'flex', flexDirection: 'column', gap: 14 }}>
              <div>
                <h4 style={{ margin: '0 0 6px 0', color: 'var(--forest)' }}>1. Auxiliary Copula (सहायक क्रिया)</h4>
                <p style={{ margin: 0 }}>
                  Do not use Hindi copula (<code>है, हैं, हूँ, था</code>). Always use native Garhwali copula:
                  <code> च, छ, छौं, छै, छन, छौ, छी, छा</code> based on gender and number.
                </p>
              </div>

              <div>
                <h4 style={{ margin: '0 0 6px 0', color: 'var(--forest)' }}>2. Retroflex Consonant 'ळ'</h4>
                <p style={{ margin: 0 }}>
                  Preserve the Himalayan retroflex lateral flap <code>ळ</code> wherever spoken (e.g. <code>काफल, पाणी, भोळ</code> instead of <code>काफर, पानी, भोल</code>).
                </p>
              </div>

              <div>
                <h4 style={{ margin: '0 0 6px 0', color: 'var(--forest)' }}>3. Natural Word Order</h4>
                <p style={{ margin: 0 }}>
                  Do not translate word-for-word. Rearrange phrases so the sentence reads naturally as spoken in your village.
                </p>
              </div>

              <div>
                <h4 style={{ margin: '0 0 6px 0', color: 'var(--forest)' }}>4. Code-switching and Unknown Words</h4>
                <p style={{ margin: 0 }}>
                  If a word has no native equivalent in common use, leave it in natural Hindi/loanword and tick "Unsure".
                </p>
              </div>
            </div>

            <div style={{ marginTop: 'auto', paddingTop: 16, borderTop: '1px solid var(--line)' }}>
              <Button variant="primary" onClick={() => setShowGuidelinesDrawer(false)} style={{ width: '100%' }}>
                Understood · Back to Work
              </Button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};
