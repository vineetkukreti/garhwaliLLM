import kafalIcon from '../assets/kafal_ai_icon.png';
import React, { useState, useEffect } from 'react';
import { PageTitle } from '../components/common/PageTitle';
import { Button } from '../components/common/Button';
import { Badge } from '../components/common/Badge';
import { Tag } from '../components/common/Tag';
import { Progress } from '../components/common/Progress';
import { AnnotatorProfile, AnnotationTask } from '../types';
import { fetchAnnotationTask, submitAnnotation, runGrammarLeakageDetector } from '../services/api';

export const AnnotatorStudio: React.FC = () => {
  const [profile, setProfile] = useState<AnnotatorProfile | null>(() => {
    try {
      const saved = localStorage.getItem('garhwali_annotator');
      return saved ? JSON.parse(saved) : null;
    } catch {
      return null;
    }
  });

  // Profile setup state
  const [inputName, setInputName] = useState('');
  const [inputDialect, setInputDialect] = useState('srinagariya');
  const [inputRegion, setInputRegion] = useState('Pauri');

  // Task & annotation state
  const [task, setTask] = useState<AnnotationTask | null>(null);
  const [mode, setMode] = useState<'auto' | 'hi-gbm' | 'gbm-hi'>('auto');
  const [doneToday, setDoneToday] = useState(14);
  const [remaining, setRemaining] = useState(36);
  const [garhwaliInput, setGarhwaliInput] = useState('');
  const [hindiMeaningInput, setHindiMeaningInput] = useState('');
  const [flagNote, setFlagNote] = useState('');
  const [showSkipBox, setShowSkipBox] = useState(false);
  const [skipReason, setSkipReason] = useState('unnatural_hindi');
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [toastMessage, setToastMessage] = useState<string | null>(null);

  const DIALECT_OPTIONS = [
    { value: 'srinagariya', label: 'Srinagariya (Central Standard)' },
    { value: 'tehriyali', label: 'Tehriyali' },
    { value: 'badhani', label: 'Badhani (Chamoli)' },
    { value: 'nagpuriya', label: 'Nagpuriya (Rudraprayag)' },
    { value: 'salani', label: 'Salani (Southern Pauri)' },
    { value: 'dhasoliya', label: 'Dhasoliya' },
    { value: 'unknown', label: 'Other / Unknown' }
  ];

  const REGION_OPTIONS = [
    'Pauri', 'Srinagar', 'Tehri', 'Chamoli', 'Rudraprayag', 'Uttarkashi', 'Dehradun', 'Kotdwar', 'Other'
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

    const res = await fetchAnnotationTask(profile.name, mode);
    setTask(res.task);
    setDoneToday(res.done_today);
    setRemaining(res.remaining);
  };

  useEffect(() => {
    if (profile) {
      loadNextTask();
    }
  }, [profile, mode]);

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
    setTimeout(() => setToastMessage(null), 2400);
  };

  const handleSubmit = async () => {
    if (!garhwaliInput.trim()) {
      alert('कृपया गढ़वळि वाक्य लिखें (Please write the Garhwali sentence)');
      return;
    }
    if (task?.task_type === 'gbm-hi' && !hindiMeaningInput.trim()) {
      alert('कृपया इसी बात का हिंदी अर्थ भी लिखें (Please provide the Hindi meaning)');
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
      await submitAnnotation({
        annotator_id: profile!.name,
        task_type: task!.task_type,
        item_id: task!.item_id,
        garhwali: garhwaliInput.trim(),
        hindi: task?.task_type === 'gbm-hi' ? hindiMeaningInput.trim() : null,
        dialect: profile!.dialect,
        region: profile!.region,
        flag_note: flagNote.trim() || null
      });

      showToast('धन्यवाद! आपका वाक्य दर्ज हो गया · Quality gate queued');
      setDoneToday((prev) => prev + 1);
      setRemaining((prev) => Math.max(0, prev - 1));
      loadNextTask();
    } catch (e: any) {
      alert(`Error submitting: ${e.message}`);
    } finally {
      setIsSubmitting(false);
    }
  };

  const handleSkip = () => {
    showToast('वाक्य छोड़ा गया (Task skipped)');
    loadNextTask();
  };

  if (!profile) {
    return (
      <div className="annotator-studio">
        <PageTitle
          eyebrow="DATA ANNOTATION STUDIO"
          title="Bilingual Speaker Setup"
          subtitle="One-time speaker identification. Dialect and regional metadata are strictly preserved per record."
        />

        <div className="annotator-setup-card">
          <div className="setup-badge-row">
            <img src={kafalIcon} alt="कafal AI" className="brand-logo-img large" />
          </div>

          <label className="field-group">
            <span>आपका नाम या पहचान (Name / Reviewer ID) <i className="req">*</i></span>
            <input
              type="text"
              value={inputName}
              onChange={(e) => setInputName(e.target.value)}
              placeholder="जैसे: सुनीता, पौड़ी या Vineet Kukreti"
              autoFocus
            />
          </label>

          <label className="field-group">
            <span>आपकी बोली / Dialect variant</span>
            <select
              value={inputDialect}
              onChange={(e) => setInputDialect(e.target.value)}
            >
              {DIALECT_OPTIONS.map((d) => (
                <option key={d.value} value={d.value}>{d.label}</option>
              ))}
            </select>
          </label>

          <label className="field-group">
            <span>आपका गृह क्षेत्र / District</span>
            <select
              value={inputRegion}
              onChange={(e) => setInputRegion(e.target.value)}
            >
              {REGION_OPTIONS.map((r) => (
                <option key={r} value={r}>{r}</option>
              ))}
            </select>
          </label>

          <Button variant="primary" onClick={handleStart} className="start-work-btn">
            अनुवाद कार्य शुरू करें (Start Annotation) <span>→</span>
          </Button>

          <p className="policy-note">
            🔒 Project Rule: Dialect variations are never flattened or coerced into a single dialect. Your authentic native speech is preserved.
          </p>
        </div>
      </div>
    );
  }

  const isGbmNative = task?.task_type === 'gbm-hi';

  return (
    <div className="annotator-studio">
      <PageTitle
        eyebrow="DATA ANNOTATION & ELICITATION"
        title="Bilingual Annotation Studio"
        subtitle="Collect clean human translations and natural Garhwali sentences with speaker provenance."
        action={
          <div className="annotator-profile-pill">
            <span>Reviewer: <b>{profile.name}</b> ({profile.dialect} · {profile.region})</span>
            <button
              className="change-profile-btn"
              onClick={() => {
                localStorage.removeItem('garhwali_annotator');
                setProfile(null);
              }}
            >
              Change
            </button>
          </div>
        }
      />

      {/* Progress & Mode Selector */}
      <div className="annotator-header-bar">
        <div className="progress-summary">
          <span className="count-big">{doneToday}</span>
          <span className="count-label">completed today · <b>{remaining}</b> remaining</span>
          <div className="annotator-progress-wrap">
            <Progress value={(doneToday / (doneToday + remaining || 1)) * 100} tone="green" />
          </div>
        </div>

        <div className="mode-toggle-group">
          <span className="mode-title">Mode:</span>
          <button
            className={`mode-btn ${mode === 'auto' ? 'active' : ''}`}
            onClick={() => setMode('auto')}
          >
            Auto Balanced
          </button>
          <button
            className={`mode-btn ${mode === 'hi-gbm' ? 'active' : ''}`}
            onClick={() => setMode('hi-gbm')}
          >
            Hindi → Garhwali
          </button>
          <button
            className={`mode-btn ${mode === 'gbm-hi' ? 'active' : ''}`}
            onClick={() => setMode('gbm-hi')}
          >
            Natural Elicitation
          </button>
        </div>
      </div>

      {/* Active Work Card */}
      <div className="annotation-work-card">
        <div className="work-card-meta">
          <span className="mono task-id">{task?.item_id || 'TASK-LOADING'}</span>
          <Badge tone={isGbmNative ? 'violet' : 'blue'}>
            {isGbmNative ? 'Natural Elicitation (अपना वाक्य)' : 'Hindi → Garhwali Translation'}
          </Badge>
          {task?.domain && <span className="domain-tag">Domain: {task.domain}</span>}
        </div>

        {/* Hindi Seed or Topic Prompt */}
        {isGbmNative ? (
          <div className="natural-prompt-box">
            <div className="prompt-head">विषय / Topic Context (अनुवाद न करें, अपनी बात कहें):</div>
            <div className="prompt-hi-text">{task?.prompt_hi}</div>
            {task?.prompt_gbm && <div className="prompt-gbm-text devanagari">{task.prompt_gbm}</div>}
            <div className="natural-tip">
              ✦ जैसे आप अपने घर या गाँव में बोलते हैं, वैसे ही स्वाभाविक गढ़वळि वाक्य लिखिए।
            </div>
          </div>
        ) : (
          <div className="seed-sentence-box">
            <div className="seed-label">नीचे दिए गए हिंदी वाक्य का प्रामाणिक गढ़वळि अनुवाद करें:</div>
            <p className="seed-text devanagari">{task?.hindi_seed || 'लोड हो रहा है…'}</p>
          </div>
        )}

        {/* Input Textareas */}
        <div className="input-fields-stack">
          <label className="annotator-label">
            <span>{isGbmNative ? 'आपका शुद्ध गढ़वळि वाक्य (देवनागरी में):' : 'गढ़वळि अनुवाद (देवनागरी):'}</span>
            <textarea
              className="devanagari annotator-textarea"
              rows={3}
              value={garhwaliInput}
              onChange={(e) => setGarhwaliInput(e.target.value)}
              placeholder="यहाँ देवनागरी में शुद्ध गढ़वळि वाक्य लिखें…"
              autoFocus
            />
          </label>

          {isGbmNative && (
            <label className="annotator-label">
              <span>इसी वाक्य का हिंदी अर्थ / Gloss:</span>
              <textarea
                className="devanagari annotator-textarea-small"
                rows={2}
                value={hindiMeaningInput}
                onChange={(e) => setHindiMeaningInput(e.target.value)}
                placeholder="हिंदी अर्थ यहाँ लिखें…"
              />
            </label>
          )}

          <label className="flag-label">
            <span>टिप्पणी या कोई संशय (Optional Flag / Reviewer Notes):</span>
            <input
              type="text"
              value={flagNote}
              onChange={(e) => setFlagNote(e.target.value)}
              placeholder="जैसे: इस बोली में 'छौं' की जगह 'छों' बोला जाता है…"
            />
          </label>
        </div>

        {/* Submission & Skip Action Buttons */}
        <div className="annotation-actions-row">
          <Button
            variant="primary"
            onClick={handleSubmit}
            disabled={isSubmitting || !garhwaliInput.trim()}
            className="submit-task-btn"
          >
            {isSubmitting ? 'जमा हो रहा है…' : 'जमा करें (Submit & Next)'} <span>→</span>
          </Button>

          <Button
            variant="secondary"
            onClick={() => setShowSkipBox(!showSkipBox)}
          >
            {showSkipBox ? 'Hide Skip Options' : 'इसे छोड़ें (Skip)'}
          </Button>
        </div>

        {/* Expandable Skip Box */}
        {showSkipBox && (
          <div className="skip-box-panel">
            <label>
              <span>छोड़ने का कारण (Reason for skipping):</span>
              <select
                value={skipReason}
                onChange={(e) => setSkipReason(e.target.value)}
              >
                {SKIP_REASONS.map((r) => (
                  <option key={r.value} value={r.value}>{r.label}</option>
                ))}
              </select>
            </label>
            <Button variant="danger" onClick={handleSkip} className="confirm-skip-btn">
              Skip this sentence
            </Button>
          </div>
        )}
      </div>

      {toastMessage && (
        <div className="toast-banner">
          <span>✓</span> {toastMessage}
        </div>
      )}
    </div>
  );
};
