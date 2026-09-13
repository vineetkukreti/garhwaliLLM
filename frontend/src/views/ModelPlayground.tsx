import React, { useState, useEffect } from 'react';
import { PageTitle } from '../components/common/PageTitle';
import { Section } from '../components/common/Section';
import { Button } from '../components/common/Button';
import { Badge } from '../components/common/Badge';
import { Tag } from '../components/common/Tag';
import {
  translateText,
  getSpeechStatus,
  transcribeAudio,
  generateTTS,
  submitFeedback,
  runGrammarLeakageDetector
} from '../services/api';
import { audioService, recorderService } from '../services/audio';
import { TranslationResult, SpeechStatus, GrammarViolation } from '../types';
import kafalIcon from '../assets/kafal_ai_icon.png';
import { LIVE_SPACE_CONFIG } from '../config/space';
import { ApiDocsModal } from '../components/common/ApiDocsModal';

export const ModelPlayground: React.FC = () => {
  const [showApiDocs, setShowApiDocs] = useState(false);
  const [srcLang, setSrcLang] = useState<'hi' | 'gbm'>('hi');
  const [tgtLang, setTgtLang] = useState<'hi' | 'gbm'>('gbm');
  const [srcText, setSrcText] = useState('');
  const [translationResult, setTranslationResult] = useState<TranslationResult | null>(null);
  const [isTranslating, setIsTranslating] = useState(false);
  const [translationError, setTranslationError] = useState<string | null>(null);
  const [numBeams, setNumBeams] = useState(4);
  const [speechStatus, setSpeechStatus] = useState<SpeechStatus | null>(null);

  // Audio / Speech State
  const [isRecording, setIsRecording] = useState(false);
  const [asrStatus, setAsrStatus] = useState('');
  const [selectedVoice, setSelectedVoice] = useState('shubh');
  const [isPlayingAudio, setIsPlayingAudio] = useState(false);
  const [ttsStatus, setTtsStatus] = useState('');

  // Flag / Feedback State
  const [showFeedbackModal, setShowFeedbackModal] = useState(false);
  const [correctionText, setCorrectionText] = useState('');
  const [feedbackSuccess, setFeedbackSuccess] = useState(false);

  // Quick Preset Prompts
  const PRESET_PROMPTS = [
    { label: 'Present Copula (1sg)', text: 'मैं ठीक हूँ।' },
    { label: 'Habitual Aspect', text: 'मैं गाँव में रहता हूँ।' },
    { label: 'Progressive Ongoing', text: 'माँ खाना बना रही है।' },
    { label: 'Transitive Ergative', text: 'मोहन ने दो पत्र लिखे।' },
    { label: 'Proper Noun Passthrough', text: 'कोटद्वार में एक नया बाज़ार खुला है।' },
    { label: 'Ablative Postposition', text: 'मैं देहरादून से हूँ।' }
  ];

  const VOICE_OPTIONS = [
    'shubh', 'aditya', 'ritu', 'priya', 'neha', 'rahul', 'pooja', 'rohan',
    'simran', 'kavya', 'amit', 'dev', 'ishita', 'shreya', 'ratan', 'varun',
    'manan', 'sumit', 'roopa', 'kabir', 'aayan', 'ashutosh', 'advait', 'anand',
    'tanya', 'tarun', 'sunny', 'mani', 'gokul', 'vijay', 'shruti', 'suhani'
  ];

  useEffect(() => {
    getSpeechStatus().then(setSpeechStatus);
  }, []);

  const handleSwap = () => {
    const prevSrc = srcLang;
    const prevTgt = tgtLang;
    setSrcLang(prevTgt);
    setTgtLang(prevSrc);
    if (translationResult?.translation) {
      setSrcText(translationResult.translation);
      setTranslationResult(null);
    }
  };

  const handleTranslate = async (textToTranslate = srcText) => {
    if (!textToTranslate.trim() || srcLang === tgtLang) return;
    setIsTranslating(true);
    setTtsStatus('');
    setTranslationError(null);
    try {
      const res = await translateText(textToTranslate, srcLang, tgtLang, numBeams);
      setTranslationResult(res);
      setCorrectionText(res.translation);
    } catch (e: any) {
      console.error(e);
      setTranslationResult(null);
      setTranslationError(e?.message || 'Translation failed. No output was produced.');
    } finally {
      setIsTranslating(false);
    }
  };

  const handleToggleRecord = async () => {
    if (isRecording) {
      setAsrStatus('Processing speech transcription…');
      try {
        const blob = await recorderService.stop();
        setIsRecording(false);
        const code = srcLang === 'gbm' ? 'hi-IN' : 'hi-IN';
        const transcript = await transcribeAudio(blob, code);
        if (transcript) {
          setSrcText(transcript);
          setAsrStatus('Transcribed successfully.');
          handleTranslate(transcript);
        } else {
          setAsrStatus('No speech detected. Please speak clearly.');
        }
      } catch (err: any) {
        setAsrStatus(`Error: ${err.message}`);
        setIsRecording(false);
      }
    } else {
      try {
        await recorderService.start();
        setIsRecording(true);
        setAsrStatus(`Listening in ${srcLang === 'hi' ? 'Hindi' : 'Garhwali'}…`);
      } catch (err: any) {
        setAsrStatus(`Microphone access error: ${err.message}`);
      }
    }
  };

  const handlePlayTTS = async () => {
    if (!translationResult?.translation) return;
    setIsPlayingAudio(true);
    setTtsStatus('Generating neural audio with Sarvam bulbul…');
    try {
      const data = await generateTTS(
        translationResult.translation,
        tgtLang,
        selectedVoice
      );
      if (data.audio_base64) {
        await audioService.playBase64Audio(
          data.audio_base64,
          data.mime_type,
          () => {
            setIsPlayingAudio(false);
            setTtsStatus('');
          },
          (err) => {
            setTtsStatus('Audio playback failed.');
            setIsPlayingAudio(false);
          }
        );
      } else {
        setTtsStatus('Generated voice synthesis preview.');
        setIsPlayingAudio(false);
      }
    } catch (e: any) {
      setTtsStatus(`TTS error: ${e.message}`);
      setIsPlayingAudio(false);
    }
  };

  const handleSubmitFeedback = async () => {
    if (!translationResult) return;
    try {
      await submitFeedback({
        source_text: translationResult.source_text,
        source_lang: translationResult.source_lang,
        target_lang: translationResult.target_lang,
        model_translation: translationResult.translation,
        corrected_translation: correctionText
      });
      setFeedbackSuccess(true);
      setTimeout(() => {
        setFeedbackSuccess(false);
        setShowFeedbackModal(false);
      }, 1400);
    } catch (e) {
      console.error(e);
    }
  };

  return (
    <div className="model-playground">
      <PageTitle
        eyebrow="MODEL TESTING & INFERENCE"
        title="Interactive Model Playground"
        subtitle="Translate between Hindi and Garhwali in real-time, test audio STT/TTS, and inspect linguistic guardrail flags."
        action={
          <div className="playground-actions-bar" style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
            <a
              href={LIVE_SPACE_CONFIG.url}
              target="_blank"
              rel="noopener noreferrer"
              style={{
                display: 'inline-flex',
                alignItems: 'center',
                gap: '6px',
                padding: '6px 14px',
                borderRadius: '8px',
                background: 'linear-gradient(135deg, #4f46e5, #4338ca)',
                color: '#ffffff',
                fontSize: '13px',
                fontWeight: 600,
                textDecoration: 'none',
                boxShadow: '0 2px 4px rgba(79, 70, 229, 0.25)',
              }}
            >
              <span>🚀 Visit Live Space to Test</span>
              <span>↗</span>
            </a>
            <button
              onClick={() => setShowApiDocs(true)}
              style={{
                display: 'inline-flex',
                alignItems: 'center',
                gap: '6px',
                padding: '6px 12px',
                borderRadius: '8px',
                background: '#f8fafc',
                border: '1px solid #cbd5e1',
                color: '#334155',
                fontSize: '13px',
                fontWeight: 600,
                cursor: 'pointer',
              }}
              title="View Python, JavaScript, and cURL code snippets to call this model via API"
            >
              <span>⚡ API Docs</span>
            </button>
            <div className="model-brand-pill" title="कafal AI Neural Inference Core">
              <img src={kafalIcon} alt="कafal AI" className="model-brand-icon-sm" />
              <span>कafal AI Engine</span>
            </div>
            <Badge tone="green">Checkpoint: {speechStatus?.model_version || 'v4.0-production'}</Badge>
          </div>
        }
      />

      {/* Preset Prompts bar */}
      <div className="prompt-presets-bar">
        <span className="preset-label">Quick Test Presets:</span>
        <div className="preset-chips">
          {PRESET_PROMPTS.map((p) => (
            <button
              key={p.label}
              className="preset-chip"
              onClick={() => {
                setSrcText(p.text);
                setSrcLang('hi');
                setTgtLang('gbm');
                handleTranslate(p.text);
              }}
            >
              {p.label}
            </button>
          ))}
        </div>
      </div>

      <div className="playground-grid">
        {/* Left Side: Source Input */}
        <section className="panel source-panel">
          <div className="panel-header-row">
            <div className="lang-selector-group">
              <span className="lang-tag-dot hi" />
              <select
                value={srcLang}
                onChange={(e) => {
                  const val = e.target.value as 'hi' | 'gbm';
                  setSrcLang(val);
                  if (val === tgtLang) setTgtLang(val === 'hi' ? 'gbm' : 'hi');
                }}
              >
                <option value="hi">हिन्दी · Hindi</option>
                <option value="gbm">गढ़वळी · Garhwali</option>
              </select>
            </div>

            <button
              className={`mic-button ${isRecording ? 'recording' : ''}`}
              onClick={handleToggleRecord}
              title="Dictate with voice recognition (Ctrl+Space)"
            >
              <span className="record-dot" />
              <span>{isRecording ? 'Stop Recording' : 'बोलें · Dictate'}</span>
            </button>
          </div>

          <textarea
            className="playground-textarea devanagari"
            placeholder={
              srcLang === 'hi'
                ? 'यहाँ हिंदी वाक्य लिखें या बोलने के लिए "बोलें" दबाएँ…'
                : 'यख गढ़वळी वाक्य लिखा या बोलणा खुणि "बोलें" दबावा…'
            }
            value={srcText}
            onChange={(e) => setSrcText(e.target.value)}
            onKeyDown={(e) => {
              if (e.key === 'Enter' && !e.shiftKey) {
                e.preventDefault();
                handleTranslate();
              }
            }}
          />

          <div className="panel-footer-row">
            <span className="char-count">{srcText.length} characters · {srcText.trim().split(/\s+/).filter(Boolean).length} words</span>
            {asrStatus && <span className="status-note">{asrStatus}</span>}
          </div>
        </section>

        {/* Center Swap Button */}
        <div className="swap-column">
          <button className="swap-round-btn" onClick={handleSwap} title="Swap Source & Target Languages">
            ⇄
          </button>
        </div>

        {/* Right Side: Target Output */}
        <section className="panel target-panel">
          <div className="panel-header-row">
            <div className="lang-selector-group">
              <span className="lang-tag-dot gbm" />
              <select
                value={tgtLang}
                onChange={(e) => {
                  const val = e.target.value as 'hi' | 'gbm';
                  setTgtLang(val);
                  if (val === srcLang) setSrcLang(val === 'hi' ? 'gbm' : 'hi');
                }}
              >
                <option value="gbm">गढ़वळी · Garhwali</option>
                <option value="hi">हिन्दी · Hindi</option>
              </select>
            </div>

            <div className="audio-voice-group">
              <select
                className="voice-picker"
                value={selectedVoice}
                onChange={(e) => setSelectedVoice(e.target.value)}
                title="Sarvam Bulbul Speaker"
              >
                {VOICE_OPTIONS.map((v) => (
                  <option key={v} value={v}>Voice: {v}</option>
                ))}
              </select>
              <button
                className="speaker-button"
                onClick={handlePlayTTS}
                disabled={!translationResult?.translation || isPlayingAudio}
                title="Listen to generated translation"
              >
                <span>🔊</span>
                <span>{isPlayingAudio ? 'Playing…' : 'सुनें · Listen'}</span>
              </button>
            </div>
            {ttsStatus && (
              <div style={{ fontSize: '11px', color: ttsStatus.toLowerCase().includes('error') || ttsStatus.toLowerCase().includes('failed') ? 'var(--coral)' : 'var(--forest)', padding: '2px 8px', background: 'var(--mint)', borderRadius: '6px', marginTop: '4px', textAlign: 'right' }}>
                {ttsStatus}
              </div>
            )}
          </div>

          <div className="translation-output-container">
            {isTranslating ? (
              <div className="translating-indicator">
                <span className="spin" />
                <span>Translating with neural model…</span>
              </div>
            ) : translationError ? (
              <p className="translation-error-text" role="alert">
                {translationError}
              </p>
            ) : translationResult ? (
              <p className="translation-result-text devanagari">
                {translationResult.translation}
              </p>
            ) : (
              <p className="translation-placeholder">
                Translation will appear here. Press "Translate" or hit Enter.
              </p>
            )}
          </div>

          <div className="panel-footer-row">
            <div className="metrics-indicators">
              {translationResult && (
                <>
                  <span className="latency-badge">{translationResult.latency_ms} ms</span>
                  <span className="beam-badge">Beams: {translationResult.num_beams}</span>
                </>
              )}
            </div>

            {translationResult && (
              <div className="output-action-btns">
                <button
                  className="flag-correction-btn"
                  onClick={() => setShowFeedbackModal(true)}
                  title="Report an error or supply corrected translation"
                >
                  🚩 Report / Correct
                </button>
                <button
                  className="copy-text-btn"
                  onClick={() => {
                    navigator.clipboard.writeText(translationResult.translation);
                  }}
                  title="Copy to clipboard"
                >
                  📋 Copy
                </button>
              </div>
            )}
          </div>
        </section>
      </div>

      {/* Control Bar */}
      <div className="playground-control-bar">
        <div className="control-left">
          <label className="param-label">
            <span>Beam Search Width:</span>
            <select
              value={numBeams}
              onChange={(e) => setNumBeams(Number(e.target.value))}
            >
              <option value={1}>1 (Greedy - Fastest)</option>
              <option value={2}>2</option>
              <option value={4}>4 (Default - Highest Quality)</option>
              <option value={8}>8 (Exhaustive)</option>
            </select>
          </label>
        </div>

        <div className="control-center">
          <Button
            variant="primary"
            onClick={() => handleTranslate()}
            disabled={!srcText.trim() || isTranslating}
            className="translate-main-btn"
          >
            {isTranslating ? 'Translating…' : 'अनुवाद करें · Translate'} <span>→</span>
          </Button>
          <Button
            variant="secondary"
            onClick={() => {
              setSrcText('');
              setTranslationResult(null);
              setTtsStatus('');
            }}
          >
            Clear
          </Button>
        </div>

        <div className="control-right">
          <span className="keyboard-tip">
            <kbd>Enter</kbd> translate · <kbd>Shift</kbd>+<kbd>Enter</kbd> new line
          </span>
        </div>
      </div>

      {/* Real-time Linguistic Machine Check Inspector */}
      {translationResult && (
        <Section title="Real-time Linguistic Guardrails & Leakage Checks" className="guardrail-section">
          {translationResult.grammar_flags.length === 0 ? (
            <div className="guardrail-pass-banner">
              <span className="check-icon">✓</span>
              <div>
                <strong>No Hindi leakage or rule violations detected</strong>
                <p>Output conforms to standard Garhwali copula, aspect, and postposition constraints.</p>
              </div>
            </div>
          ) : (
            <div className="guardrail-warnings-list">
              {translationResult.grammar_flags.map((flag, idx) => (
                <div key={idx} className={`guardrail-warning-card severity-${flag.severity}`}>
                  <span className="warn-icon">!</span>
                  <div className="warn-content">
                    <strong>{flag.title}</strong>
                    <p>{flag.description}</p>
                    {flag.matched_text && (
                      <span className="matched-marker">Matched token: <code>"{flag.matched_text}"</code></span>
                    )}
                  </div>
                  <Badge tone={flag.severity === 'hard' ? 'red' : 'amber'}>
                    {flag.severity.toUpperCase()} VIOLATION
                  </Badge>
                </div>
              ))}
            </div>
          )}
        </Section>
      )}

      {/* Feedback & Correction Modal */}
      {showFeedbackModal && (
        <div className="feedback-modal-overlay" onClick={() => setShowFeedbackModal(false)}>
          <div className="feedback-modal-card" onClick={(e) => e.stopPropagation()}>
            <div className="modal-top">
              <h3>Submit Translation Correction</h3>
              <button className="close-btn" onClick={() => setShowFeedbackModal(false)}>×</button>
            </div>
            <p className="modal-subtitle">
              Your verified translation will be tagged as high-quality human data and queued for the next training iteration.
            </p>

            <div className="source-reference-box">
              <span className="box-tag">Source ({srcLang.toUpperCase()}):</span>
              <p className="devanagari">{translationResult?.source_text}</p>
            </div>

            <label className="modal-label">
              <span>Model Output:</span>
              <p className="modal-model-text devanagari">{translationResult?.translation}</p>
            </label>

            <label className="modal-label">
              <span>Corrected Garhwali Translation:</span>
              <textarea
                className="modal-textarea devanagari"
                value={correctionText}
                onChange={(e) => setCorrectionText(e.target.value)}
                placeholder="यहाँ सही शुद्ध गढ़वळि अनुवाद लिखें…"
              />
            </label>

            <div className="modal-footer">
              {feedbackSuccess ? (
                <span className="success-msg">✓ धन्यवाद! Submitted to Review Queue for human verification.</span>
              ) : (
                <>
                  <Button variant="secondary" onClick={() => setShowFeedbackModal(false)}>
                    Cancel
                  </Button>
                  <Button
                    variant="primary"
                    onClick={handleSubmitFeedback}
                    disabled={!correctionText.trim()}
                  >
                    Submit Verified Correction
                  </Button>
                </>
              )}
            </div>
          </div>
        </div>
      )}

      {/* Programmatic API Documentation Modal */}
      <ApiDocsModal isOpen={showApiDocs} onClose={() => setShowApiDocs(false)} />
    </div>
  );
};
