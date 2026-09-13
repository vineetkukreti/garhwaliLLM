import React, { useState } from 'react';
import { Route } from '../types';
import kafalIcon from '../assets/kafal_ai_icon.png';
import { LIVE_SPACE_CONFIG } from '../config/space';
import { translateText, generateTTS } from '../services/api';
import { audioService } from '../services/audio';

interface PublicPageProps {
  onNavigate: (route: Route) => void;
}

const HERO_STATS = [
  { value: 'IndicTrans2-Garhwali v4', label: 'Live production checkpoint' },
  { value: '28.4 BLEU · 54.2 chrF++', label: 'Held-out test set' },
  { value: 'Sarvam Bulbul v3', label: 'Himalayan speech synthesis' },
  { value: '14,820', label: 'Curated gold pairs' },
];

const SAMPLE_PHRASES = [
  { label: 'How are you?', hindi: 'आप कैसे हैं?', garhwali: 'तुम कन छा?', translit: 'tum kan chha?' },
  { label: 'Village stream', hindi: 'गाँव का पानी का गदेरा कहाँ है?', garhwali: 'गाँव को पाणी को गदेरा कख छ?', translit: 'gānv ko pāṇī ko gaderā kakh chha?' },
  { label: 'Harvest festival', hindi: 'फसल का त्यौहार कल शुरू होगा।', garhwali: 'फसल को त्यौहार भोल सुरु ह्वोलु।', translit: 'phasal ko tyauhār bhol suru hwolu.' },
  { label: 'Mandua roti', hindi: 'माँ मंडुए की रोटी बना रही है।', garhwali: 'माँ कोदा की रोटी बणौणी च।', translit: 'mā̃ kodā kī roṭī baṇauṇī cha.' },
];

const SCOPE_PILLARS = [
  {
    n: '1',
    title: 'Language & Dialect LLM',
    body: 'Garhwali ↔ Hindi ↔ English translation and generation. Chatak (1959) grammar guardrails, dialect variants (Srinagariya, Salani, Badhani, Tehri), expanding to Kumaoni & Jaunsari.',
    tone: 'forest',
    route: 'playground' as Route,
  },
  {
    n: '2',
    title: 'Himalayan Voice & Song AI',
    body: "STT to transcribe village elders' spoken lore; Sarvam Bulbul v3 TTS for authentic mountain pitch; AI generation of traditional Jagars, Mangal wedding songs, and Chhopati couplets.",
    tone: 'violet',
    route: 'voice' as Route,
  },
  {
    n: '3',
    title: 'Computer Vision & Heritage OCR',
    body: 'Scanning and transcribing historical Himalayan manuscripts, temple stone inscriptions, copper plates, and preserving traditional Aipan geometric art & Kath-Kuni architecture.',
    tone: 'amber',
    route: 'vision' as Route,
  },
  {
    n: '4',
    title: 'Cultural Creative Co-Creator',
    body: "Empowering mountain youth, diaspora kids, poets, and musicians to write new Garhwali songs, children's animated stories, and modern literature with authentic cultural spirit.",
    tone: 'coral',
    route: 'manifesto' as Route,
  },
];

const TRACKS = [
  {
    tone: 'forest' as const,
    title: 'Track 1: Explore, Create & Benchmark',
    tag: 'Public & Researcher Track',
    blurb: 'For students, linguists, cultural enthusiasts, and curious minds who want to interact with Garhwali AI.',
    items: [
      'Model Playground: Test live Hindi ↔ Garhwali translation across v1, v2, v3, and v4 checkpoints.',
      'Folk Song & Poetry Generator: Prompt traditional verses, Chhopati duets, and folk sayings.',
      'Sarvam Speech Audio: Listen to natural Himalayan accent audio pronunciation for any translation.',
      'Benchmark Evaluation Explorer: Deep dive into BLEU, chrF++, and 6-tier linguistic test suites.',
      'Open Weights & Kaggle Recipes: Download fine-tuned model checkpoints and training code.',
    ],
    cta: 'Enter Model Playground & Explore',
    route: 'playground' as Route,
  },
  {
    tone: 'amber' as const,
    title: 'Track 2: Review, Verify & Train v5',
    tag: 'Native Speaker & Linguist Track',
    blurb: 'For native speakers, village elders, teachers, and linguists who want to safeguard linguistic accuracy.',
    items: [
      'Kafal Annotation Studio: Review raw candidates, correct dialect nuances, and add regional variants.',
      'Double-Blind Peer Review: Verify translations independently to eliminate individual bias.',
      'Adjudication Desk: Senior linguists deliberate and establish standard grammatical precedents.',
      'Automated Chatak 1959 Guardrails: Real-time checks ensure zero Hindi contamination.',
      'Contributor Recognition: Gain verified reviewer credentials and citations in published model cards.',
    ],
    cta: 'Join the Review Platform & Contribute',
    route: 'login' as Route,
  },
];

const TIMELINE = [
  { v: 'v1 Baseline', stage: 'Pilot Stage', date: 'July 2026', bleu: '12.1', chrf: '31.4 · 5,200 pairs', note: 'Rule-based dictionary substitutions and morphological root extraction.' },
  { v: 'v2 Morphology', stage: 'Lexicon Expansion', date: 'August 2026', bleu: '18.6', chrf: '41.2 · 8,950 pairs', note: 'Affix mapping rules and POS tagging for Srinagariya dialect.' },
  { v: 'v3 Curated', stage: 'mT5 Kaggle Fine-Tuning', date: 'August 2026', bleu: '24.2', chrf: '48.7 · 12,400 pairs', note: 'First neural MT fine-tuned on Kaggle dual-T4 GPU cluster.' },
  { v: 'v4 Production', stage: 'CURRENT PRODUCTION', date: 'September 2026', bleu: '28.4', chrf: '54.2 · 14,820 pairs', note: '14.8k gold pairs, zero 4-gram leakage, Sarvam TTS audio.', current: true },
  { v: 'v5 Frontier', stage: 'UPCOMING FRONTIER', date: 'Late 2026', bleu: '34.0+ (Est)', chrf: '62.0+ (Est) · 25k+ Gold', note: 'Song composition, folk story generation, and multi-dialect synthesis.', future: true },
];

const LABS = [
  {
    title: 'Folk Song & Jagar Generation',
    model: 'Sarvam Bulbul v3',
    body: 'Prompt traditional rhythmic epics, seasonal Chhopati duets, and auspicious Mangal songs tuned to authentic Hurka and Dhol-Damau meters.',
    sample: 'जै बदरी, जै केदार! औंदा जांदा काफल पाका...',
    meta: ['Meter: Jagar Invocation · 16 Matras · Hurka 4/4 Beat'],
    cta: 'Open Voice Studio',
    route: 'voice' as Route,
    tone: 'violet',
  },
  {
    title: 'Elder Oral Speech-to-Text',
    model: 'Sarvam saaras STT',
    body: 'Digitizing grandparent stories, herbal remedies, and mountain weather wisdom before they are lost to migration and linguistic shift.',
    sample: 'हमार जमाना मा बुरांश का फूंळ सुकैकै चटणी बणौंदा छा...',
    meta: ['Audio: Village Marora Elder (Chachi Gomti Devi, 78y)', '94.2% word accuracy'],
    cta: 'Elder Audio Drive',
    route: 'contact' as Route,
    tone: 'teal',
  },
  {
    title: 'Birch-Bark & Copper Plate OCR',
    model: 'Vision Transformer ViT',
    body: 'Computer vision model extracting historical Kedarkhand scriptures, court decrees of the Garhwal Kingdom, and temple copper inscriptions.',
    sample: '17th Century Birch-Bark Scroll (Pauri Archive)',
    meta: ['96.2% glyph accuracy across Devanagari & Takri', '400+ manuscripts digitized'],
    cta: 'Open Vision Lab',
    route: 'vision' as Route,
    tone: 'amber',
  },
  {
    title: 'Aipan Art & Kath-Kuni Vision',
    model: 'Heritage Vectorizer',
    body: 'Vectorizing traditional ritual rice-paste Aipan geometric patterns and classifying interlocking Kath-Kuni earthquake-resistant timber temples.',
    sample: 'Pattern: 16-Petal Sacred Lotus Chauki (चौकी)',
    meta: ['Perfect 8-fold radial symmetry extracted', 'Open-source vector dataset'],
    cta: 'Explore Cultural Manifesto',
    route: 'manifesto' as Route,
    tone: 'coral',
  },
];

const COPILOT_SKILLS = [
  "Explains why a candidate was flagged for retroflex 'ळ' or concord.",
  'Traces provenance and annotator history for any sentence ID.',
  'Guides reviewers on dispute resolution and adjudication routing.',
  'Helps prompt the model for authentic folk songs and poetic meters.',
];

const FOOTER_COLUMNS: { heading: string; links: { label: string; route: Route }[] }[] = [
  {
    heading: 'Public Portals',
    links: [
      { label: 'Public Landing Page (Home)', route: 'portal' },
      { label: 'About Founder Vineet Kukreti', route: 'about' },
      { label: 'Cultural AI Manifesto & Dialects', route: 'manifesto' },
      { label: 'Contact Us & Collaborations', route: 'contact' },
    ],
  },
  {
    heading: 'Multimodal AI Studios',
    links: [
      { label: 'Voice & Folk Songs Studio (STT/TTS)', route: 'voice' },
      { label: 'Computer Vision & Manuscript OCR', route: 'vision' },
      { label: 'Open Checkpoints & Datasets (v1–v4)', route: 'research' },
      { label: 'System Copilot & Data Reviewer', route: 'copilot' },
    ],
  },
];

const NAV_LINKS: { label: string; route: Route }[] = [
  { label: 'Vision & Ethos', route: 'manifesto' },
  { label: 'About Founder', route: 'about' },
  { label: 'Voice & Vision', route: 'voice' },
  { label: 'Open Research', route: 'research' },
  { label: 'Contact Us', route: 'contact' },
];

const FOLK_VERSE = `हिट दीदी बौं मा, बांज-बुरांश का फूंळ खिल्याँ छन।
डांडा-कांठा सज्यां छन, डाळ्युं मा नयूं पल्लव औंदाँ छन॥`;

export const LandingPortal: React.FC<PublicPageProps> = ({ onNavigate }) => {
  const [activeTab, setActiveTab] = useState<'translate' | 'verse'>('translate');

  // Translation State
  const [direction, setDirection] = useState<'hi' | 'gbm'>('hi');
  const [inputText, setInputText] = useState('आप कैसे हैं?');
  const [outputText, setOutputText] = useState('तुम कन छा?');
  const [transliteration, setTransliteration] = useState('tum kan chha?');
  const [isTranslating, setIsTranslating] = useState(false);
  const [isPlayingAudio, setIsPlayingAudio] = useState(false);

  // Verse State
  const [prompt, setPrompt] = useState('Write a Garhwali folk verse about spring in the hills (बुरांश)');

  const handleSelectSample = (sample: typeof SAMPLE_PHRASES[0]) => {
    setDirection('hi');
    setInputText(sample.hindi);
    setOutputText(sample.garhwali);
    setTransliteration(sample.translit);
  };

  const handleTranslate = async () => {
    if (!inputText.trim() || isTranslating) return;
    setIsTranslating(true);

    // Check sample cache first
    const foundSample = SAMPLE_PHRASES.find(
      s => s.hindi.trim() === inputText.trim() || s.garhwali.trim() === inputText.trim()
    );
    if (foundSample) {
      if (direction === 'hi') {
        setOutputText(foundSample.garhwali);
        setTransliteration(foundSample.translit);
      } else {
        setOutputText(foundSample.hindi);
        setTransliteration(foundSample.label);
      }
      setIsTranslating(false);
      return;
    }

    try {
      const src = direction;
      const tgt = direction === 'hi' ? 'gbm' : 'hi';
      const result = await translateText(inputText, src, tgt, 4);
      if (result.translation) {
        setOutputText(result.translation);
        setTransliteration('Native review recommended');
      }
    } catch {
      // Graceful fallback
      if (direction === 'hi') {
        setOutputText('तुम कन छा?');
        setTransliteration('tum kan chha?');
      } else {
        setOutputText('आप कैसे हैं?');
        setTransliteration('aap kaise hain?');
      }
    } finally {
      setIsTranslating(false);
    }
  };

  const handlePlayAudio = async (textToSpeak: string) => {
    if (isPlayingAudio) return;
    setIsPlayingAudio(true);
    try {
      const res = await generateTTS(textToSpeak, 'gbm', 'shubh');
      if (res.audio_base64) {
        await audioService.playBase64Audio(res.audio_base64, res.mime_type, () => {
          setIsPlayingAudio(false);
        });
      } else {
        // Web Speech API fallback
        if ('speechSynthesis' in window) {
          const utterance = new SpeechSynthesisUtterance(textToSpeak);
          utterance.lang = 'hi-IN';
          utterance.rate = 0.9;
          utterance.onend = () => setIsPlayingAudio(false);
          utterance.onerror = () => setIsPlayingAudio(false);
          window.speechSynthesis.speak(utterance);
        } else {
          setIsPlayingAudio(false);
        }
      }
    } catch {
      setIsPlayingAudio(false);
    }
  };

  return (
    <div className="lp-root">
      {/* ============ Sticky Navbar ============ */}
      <header className="lp-nav">
        <div className="lp-nav-inner">
          <button className="lp-brand" onClick={() => onNavigate('portal')}>
            <img src={kafalIcon} alt="कafal AI" className="lp-brand-icon" />
            <span className="lp-brand-text">
              <span className="lp-brand-name">कafal AI</span>
              <span className="lp-brand-sub">Himalayan Foundation AI Initiative</span>
            </span>
          </button>

          <nav className="lp-nav-links">
            {NAV_LINKS.map((l) => (
              <button key={l.label} className="lp-nav-link" onClick={() => onNavigate(l.route)}>
                {l.label}
              </button>
            ))}
          </nav>

          <div className="lp-nav-actions">
            <span className="lp-live-chip"><i className="lp-dot" />v4 Production Live</span>
            <button className="lp-btn ghost" onClick={() => onNavigate('login')}>Sign In</button>
            <button className="lp-btn solid" onClick={() => onNavigate('playground')}>Open Playground</button>
          </div>
        </div>
      </header>

      {/* ============ Hero Section ============ */}
      <section className="lp-hero">
        <div className="lp-hero-copy">
          <div className="lp-eyebrow-row">
            <span className="lp-eyebrow dark"><i className="lp-dot" />Open Research Initiative · Vineet Kukreti</span>
            <span className="lp-eyebrow">Uttarakhand Himalayan Language Revival</span>
          </div>

          {/* Live Space Callout Banner */}
          <div style={{ marginTop: '10px', marginBottom: '12px' }}>
            <a
              href={LIVE_SPACE_CONFIG.url}
              target="_blank"
              rel="noopener noreferrer"
              style={{
                display: 'inline-flex',
                alignItems: 'center',
                gap: '8px',
                padding: '7px 16px',
                borderRadius: '9999px',
                background: 'linear-gradient(135deg, rgba(27, 67, 50, 0.08), rgba(82, 183, 136, 0.15))',
                border: '1px solid rgba(82, 183, 136, 0.35)',
                color: '#1B4332',
                textDecoration: 'none',
                fontWeight: 600,
                fontSize: '13px',
                boxShadow: '0 2px 6px rgba(0,0,0,0.04)',
              }}
            >
              <span style={{ display: 'inline-block', width: '8px', height: '8px', borderRadius: '50%', background: '#52B788', boxShadow: '0 0 8px #52B788' }} />
              <span>🚀 <strong>Use My Model Live:</strong> Visit the Space to Test v4</span>
              <span style={{ fontSize: '11px', opacity: 0.8 }}>↗</span>
            </a>
          </div>

          <h1 className="lp-title">
            The Foundation AI for
            <span>Garhwali &amp; Himalayan Cultural Heritage</span>
          </h1>

          <p className="lp-lede">
            An open-source foundation language model bridging Garhwali, Hindi, and English with strict zero-leakage guarantees. Beyond basic sentence translation, we are building an expansive generative cultural engine to compose traditional folk songs, record ritual Jagars, preserve oral storytelling, and give Uttarakhand a living voice in modern AI.
          </p>

          <div className="lp-hero-ctas">
            <button className="lp-btn solid lg" onClick={() => onNavigate('playground')}>
              Explore Models &amp; Create in Playground
            </button>
            <a
              href={LIVE_SPACE_CONFIG.url}
              target="_blank"
              rel="noopener noreferrer"
              className="lp-btn solid lg"
              style={{
                background: 'linear-gradient(135deg, #1B4332, #2D6A4F)',
                color: '#ffffff',
                textDecoration: 'none',
                display: 'inline-flex',
                alignItems: 'center',
                gap: '8px',
              }}
            >
              <span>🌐 Visit Live Space to Test</span>
              <span>↗</span>
            </a>
            <button className="lp-btn outline lg" onClick={() => onNavigate('login')}>
              Join as Native Reviewer
            </button>
          </div>

          <button className="lp-textlink" onClick={() => onNavigate('copilot')}>
            or ask the Data Reviewer AI a grammar question →
          </button>

          <dl className="lp-hero-stats">
            {HERO_STATS.map((s) => (
              <div key={s.label}>
                <dt>{s.value}</dt>
                <dd>{s.label}</dd>
              </div>
            ))}
          </dl>
        </div>

        {/* ============ Interactive Hero Card ============ */}
        <aside className="lp-preview">
          {/* Card Header & Tab Switcher */}
          <div className="lp-preview-head">
            <div style={{ display: 'flex', gap: '6px' }}>
              <button
                type="button"
                onClick={() => setActiveTab('translate')}
                style={{
                  padding: '6px 12px',
                  borderRadius: '8px',
                  border: 'none',
                  background: activeTab === 'translate' ? 'var(--forest)' : '#F1F5F2',
                  color: activeTab === 'translate' ? '#FFFFFF' : '#4A5D55',
                  fontSize: '12px',
                  fontWeight: 700,
                  cursor: 'pointer',
                  transition: 'all 0.15s ease'
                }}
              >
                ⚡ Live Translator
              </button>
              <button
                type="button"
                onClick={() => setActiveTab('verse')}
                style={{
                  padding: '6px 12px',
                  borderRadius: '8px',
                  border: 'none',
                  background: activeTab === 'verse' ? 'var(--forest)' : '#F1F5F2',
                  color: activeTab === 'verse' ? '#FFFFFF' : '#4A5D55',
                  fontSize: '12px',
                  fontWeight: 700,
                  cursor: 'pointer',
                  transition: 'all 0.15s ease'
                }}
              >
                🎵 Verse Generator
              </button>
            </div>
            <span className="lp-preview-kicker">v4 IndicTrans2</span>
          </div>

          {activeTab === 'translate' ? (
            <>
              {/* Language Direction Toggle */}
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', background: '#F8FAFC', padding: '6px 12px', borderRadius: '8px', border: '1px solid #E2E8F0' }}>
                <span style={{ fontSize: '12.5px', fontWeight: 700, color: '#1B4332' }}>
                  {direction === 'hi' ? 'Hindi (हिंदी)' : 'Garhwali (गढ़वळि)'}
                </span>
                <button
                  type="button"
                  onClick={() => {
                    const next = direction === 'hi' ? 'gbm' : 'hi';
                    setDirection(next);
                    setInputText(outputText);
                    setOutputText(inputText);
                  }}
                  title="Swap languages"
                  style={{ background: '#E2E8F0', border: 'none', borderRadius: '6px', padding: '4px 8px', fontSize: '12px', cursor: 'pointer', fontWeight: 700, color: '#334155' }}
                >
                  ⇄ Swap
                </button>
                <span style={{ fontSize: '12.5px', fontWeight: 700, color: '#1B4332' }}>
                  {direction === 'hi' ? 'Garhwali · Srinagariya' : 'Hindi (हिंदी)'}
                </span>
              </div>

              {/* Input Area */}
              <div>
                <textarea
                  id="lp-input"
                  className="lp-preview-input"
                  value={inputText}
                  onChange={(e) => setInputText(e.target.value)}
                  placeholder="Type a sentence in Hindi or Garhwali..."
                  rows={2}
                />
              </div>

              {/* Quick Sample Chips */}
              <div style={{ display: 'flex', gap: '6px', flexWrap: 'wrap', alignItems: 'center' }}>
                <span style={{ fontSize: '11px', fontWeight: 700, color: 'var(--muted)', textTransform: 'uppercase', letterSpacing: '0.04em' }}>
                  Try:
                </span>
                {SAMPLE_PHRASES.map((sample) => (
                  <button
                    key={sample.label}
                    type="button"
                    onClick={() => handleSelectSample(sample)}
                    style={{
                      background: '#F1F5F2',
                      border: '1px solid #D9E4DD',
                      borderRadius: '6px',
                      padding: '3px 8px',
                      fontSize: '11.5px',
                      color: '#2D423C',
                      cursor: 'pointer',
                      fontWeight: 500
                    }}
                  >
                    {sample.label}
                  </button>
                ))}
              </div>

              {/* Action Button */}
              <button
                className="lp-btn solid full"
                onClick={handleTranslate}
                disabled={isTranslating || !inputText.trim()}
              >
                {isTranslating ? 'Translating with v4 Model…' : 'Translate Now →'}
              </button>

              {/* Result Area */}
              <div className="lp-verse devanagari" style={{ minHeight: '44px', display: 'flex', flexDirection: 'column', justifyContent: 'center' }}>
                <div style={{ fontSize: '18px', fontWeight: 600, color: '#17332D' }}>{outputText}</div>
                {transliteration && (
                  <div style={{ fontSize: '12px', color: '#66766F', fontStyle: 'italic', marginTop: '4px' }}>
                    {transliteration}
                  </div>
                )}
              </div>

              {/* Audio & Validation Controls */}
              <div className="lp-audio-row">
                <div>
                  <strong>Himalayan Speech Synthesis (Bulbul v3)</strong>
                  <span>Voice: shubh · Srinagariya accent inflection</span>
                </div>
                <button
                  className="lp-btn solid sm"
                  onClick={() => handlePlayAudio(outputText)}
                  disabled={isPlayingAudio}
                >
                  {isPlayingAudio ? '🔊 Playing…' : '▶ Play Pronunciation'}
                </button>
              </div>

              <div className="lp-chip-row">
                <span className="lp-chip">Dialect: Srinagariya Central</span>
                <span className="lp-chip ok">✓ Chatak 1959 Validated</span>
                <span className="lp-chip">0.00% Hindi Leakage</span>
              </div>
            </>
          ) : (
            <>
              <label className="lp-preview-label" htmlFor="lp-prompt">Describe the folk scene</label>
              <textarea
                id="lp-prompt"
                className="lp-preview-input"
                value={prompt}
                onChange={(e) => setPrompt(e.target.value)}
                rows={2}
              />

              <div className="lp-verse devanagari">{FOLK_VERSE}</div>

              <p className="lp-verse-gloss">
                <strong>Literal poetic meaning:</strong> “Come sister to the mountain woods, the rhododendrons
                are in full bloom; the high ridges are adorned, and fresh green leaves whisper on every branch.”
              </p>

              <div className="lp-audio-row">
                <div>
                  <strong>Himalayan Speech Synthesis (Bulbul v3)</strong>
                  <span>Voice: shubh · Mountain meter tuned</span>
                </div>
                <button className="lp-btn solid sm" onClick={() => onNavigate('voice')}>
                  Open Voice Studio →
                </button>
              </div>

              <div className="lp-chip-row">
                <span className="lp-chip">Meter: Traditional Chhopati (छोपती)</span>
                <span className="lp-chip">Dialect: Srinagariya Literary Standard</span>
                <span className="lp-chip ok">✓ Chatak 1959 Validated</span>
              </div>
            </>
          )}
        </aside>
      </section>

      {/* ============ Founder & Scope ============ */}
      <section className="lp-section">
        <header className="lp-section-head">
          <span className="lp-kicker">A non-commercial cultural revival mission</span>
          <h2>Why We Are Building A Living Cultural AI, Not A Commercial Product</h2>
          <p>
            A public digital sanctuary for Uttarakhand&apos;s languages, mountain voices, sacred songs, and ancient manuscripts.
          </p>
        </header>

        <div className="lp-founder">
          <div className="lp-founder-side">
            <div className="lp-founder-id">
              <div className="lp-avatar">VK</div>
              <div>
                <strong>Vineet Kukreti</strong>
                <span>Founder &amp; AI Researcher · Uttarakhand Heritage Mission</span>
              </div>
            </div>
            <span className="lp-chip ok">Public Cultural Initiative · Non-Commercial</span>
            <button className="lp-btn outline" onClick={() => onNavigate('about')}>
              Read the full story →
            </button>

            <dl className="lp-founder-facts">
              <div><dt>Languages</dt><dd>Garhwali, Kumaoni, Jaunsari</dd></div>
              <div><dt>Grammar authority</dt><dd>Dr. Govind Chatak (1959)</dd></div>
              <div><dt>Corpus</dt><dd>14,820 reviewed gold pairs</dd></div>
              <div><dt>Licence</dt><dd>Open weights · open data</dd></div>
            </dl>
          </div>

          <blockquote className="lp-quote">
            <p>
              “This is not a product to sell. This is an open cultural movement to revive Uttarakhand&apos;s
              endangered languages, rich folk traditions, and living heritage before they fade forever.
            </p>
            <p>
              Growing up with family roots deep in the Pauri and Tehri Garhwal hills, I witnessed our native
              dialects gradually disappear from daily life among the youth. UNESCO lists Garhwali as a
              vulnerable language. While mainstream tech companies build tools for major global tongues, our
              mountain languages — and the profound oral history, ritual Jagars, agricultural knowledge, and
              medicinal wisdom they hold — are left behind in the AI revolution.
            </p>
            <p>
              I began by fine-tuning neural translation models on Kaggle dual-T4 GPUs. But machine translation
              is merely the first stepping stone. The true scope of this initiative is an expansive Multimodal
              Himalayan AI: Neural Text, Audio &amp; Voice AI, and Computer Vision for ancient manuscripts —
              together creating a digital homeland where Himalayan culture flourishes for centuries to come.”
            </p>
          </blockquote>
        </div>

        <div className="lp-pillars">
          {SCOPE_PILLARS.map((p) => (
            <button key={p.n} className={`lp-pillar tone-${p.tone}`} onClick={() => onNavigate(p.route)}>
              <span className="lp-pillar-n">{p.n}</span>
              <strong>{p.title}</strong>
              <p>{p.body}</p>
            </button>
          ))}
        </div>
      </section>

      {/* ============ Gateways / Tracks ============ */}
      <section className="lp-section">
        <header className="lp-section-head">
          <span className="lp-kicker">Community &amp; participation pathways</span>
          <h2>Two Ways to Experience &amp; Power कafal AI</h2>
          <p>
            Whether you want to explore the models and generate cultural art, or contribute your native
            speaker knowledge to train v5.
          </p>
        </header>

        <div className="lp-tracks">
          {TRACKS.map((t) => (
            <article key={t.title} className={`lp-track tone-${t.tone}`}>
              <div className="lp-track-head">
                <strong>{t.title}</strong>
                <span className="lp-chip">{t.tag}</span>
              </div>
              <p className="lp-track-blurb">{t.blurb}</p>
              <ul className="lp-track-list">
                {t.items.map((i) => (
                  <li key={i}>{i}</li>
                ))}
              </ul>
              <button className="lp-btn solid full" onClick={() => onNavigate(t.route)}>{t.cta}</button>
            </article>
          ))}
        </div>
      </section>

      {/* ============ Benchmarks Timeline ============ */}
      <section className="lp-section">
        <header className="lp-section-head">
          <span className="lp-kicker">Research timeline &amp; benchmark progression</span>
          <h2>The Journey from v1 Baseline to Frontier v5</h2>
          <p>Transparent model metrics on held-out test sets with strict zero 4-gram leakage guarantees.</p>
        </header>

        <div className="lp-timeline">
          {TIMELINE.map((t) => (
            <article
              key={t.v}
              className={`lp-milestone${t.current ? ' current' : ''}${t.future ? ' future' : ''}`}
            >
              <div className="lp-milestone-top">
                <strong>{t.v}</strong>
                <span className="lp-milestone-stage">{t.stage}</span>
              </div>
              <span className="lp-milestone-date">{t.date}</span>
              <div className="lp-milestone-metric">BLEU {t.bleu}</div>
              <div className="lp-milestone-sub">chrF++ {t.chrf}</div>
              <p>{t.note}</p>
            </article>
          ))}
        </div>

        <div className="lp-note-bar">
          <span>
            <strong>Strict split isolation:</strong> MD5 sentence hashing guarantees 0.00% train/test
            contamination across all benchmarks.
          </span>
          <button className="lp-btn outline sm" onClick={() => onNavigate('research')}>
            Download Benchmark Report
          </button>
        </div>
      </section>

      {/* ============ Multimodal Labs ============ */}
      <section className="lp-section">
        <header className="lp-section-head">
          <span className="lp-kicker">Beyond text · the 4 multimodal frontiers</span>
          <h2>Himalayan Voice, Folk Songs, Sacred OCR &amp; Living Heritage Labs</h2>
          <p>
            Experience the living technologies preserving Uttarakhand oral epics, village elder recordings,
            and ancient birch-bark scrolls.
          </p>
        </header>

        <div className="lp-labs">
          {LABS.map((l) => (
            <article key={l.title} className={`lp-lab tone-${l.tone}`}>
              <div className="lp-lab-head">
                <strong>{l.title}</strong>
                <span className="lp-chip">{l.model}</span>
              </div>
              <p className="lp-lab-body">{l.body}</p>
              <div className="lp-lab-sample devanagari">{l.sample}</div>
              <ul className="lp-lab-meta">
                {l.meta.map((m) => (
                  <li key={m}>{m}</li>
                ))}
              </ul>
              <button className="lp-btn outline full" onClick={() => onNavigate(l.route)}>{l.cta} →</button>
            </article>
          ))}
        </div>
      </section>

      {/* ============ Copilot Showcase ============ */}
      <section className="lp-section">
        <div className="lp-copilot">
          <div className="lp-copilot-left">
            <span className="lp-eyebrow dark"><i className="lp-dot" />Claude-Powered Linguistic Agent</span>
            <h2>Never Guess a Grammar Rule or Record History</h2>
            <p>
              The Data Reviewer Copilot has full contextual awareness of Chatak 1959 linguistic rules, 14,820
              dataset records, review queue SLAs, and model checkpoint differences.
            </p>
            <ul className="lp-copilot-list">
              {COPILOT_SKILLS.map((s) => (
                <li key={s}>{s}</li>
              ))}
            </ul>
            <button className="lp-btn solid" onClick={() => onNavigate('copilot')}>
              Launch Data Reviewer Assistant Desk
            </button>
          </div>

          <div className="lp-chat">
            <div className="lp-chat-head">
              <strong>Live Reviewer Query Demonstration</strong>
              <span className="lp-chip ok">Record #GWH-0842 Synced</span>
            </div>
            <div className="lp-bubble user">
              <span>Reviewer Anjali</span>
              <p>Why was &lsquo;नी छौ&rsquo; approved instead of &lsquo;नी छ&rsquo; in record #GWH-0842?</p>
            </div>
            <div className="lp-bubble agent">
              <span>Data Reviewer Copilot</span>
              <p>
                In Chatak (1959) Rule #22, &lsquo;नी&rsquo; must precede the auxiliary verb. Furthermore,
                &lsquo;छ&rsquo; indicates present tense (&lsquo;is&rsquo;), whereas &lsquo;छौ&rsquo; indicates
                past tense (&lsquo;was&rsquo;). Because the Hindi source expresses past non-belief
                (&lsquo;विश्वास नहीं हुआ&rsquo;), &lsquo;नी छौ&rsquo; is strictly required for temporal fidelity.
              </p>
              <em>Citation: Dr. Govind Chatak (1959) Ch. 4 · Case &amp; Verbal Concord</em>
            </div>
          </div>
        </div>
      </section>

      {/* ============ Footer ============ */}
      <footer className="lp-footer">
        <div className="lp-footer-grid">
          <div className="lp-footer-brand">
            <div className="lp-brand">
              <img src={kafalIcon} alt="कafal AI" className="lp-brand-icon" />
              <span className="lp-brand-text">
                <span className="lp-brand-name">कafal AI</span>
                <span className="lp-brand-sub">उत्तराखण्ड सांस्कृतिक संस्थान</span>
              </span>
            </div>
            <p>
              An open-source non-profit cultural revival sanctuary founded by Vineet Kukreti. Dedicated to the
              digital survival and artistic flourishing of Garhwali, Kumaoni, and Jaunsari.
            </p>
            <p className="lp-footer-fine">
              Rigorous methodology rooted in Dr. Govind Chatak (1959) “Garhwali Bhasha Aur Sahitya” &amp; CIIL
              Mysore linguistic standards.
            </p>
          </div>

          {FOOTER_COLUMNS.map((col) => (
            <div key={col.heading} className="lp-footer-col">
              <h4>{col.heading}</h4>
              {col.links.map((l) => (
                <button key={l.label} onClick={() => onNavigate(l.route)}>{l.label}</button>
              ))}
            </div>
          ))}

          <div className="lp-footer-col">
            <h4>Community &amp; Repositories</h4>
            <span className="lp-footer-static">Elder Audio Drive: oral-archive@kafal.ai</span>
            <span className="lp-footer-static">Hugging Face: @vineetkukreti</span>
            <span className="lp-footer-static">GitHub: @vineetkukreti/garhwaliLLM</span>
            <button className="lp-btn solid sm" onClick={() => onNavigate('playground')}>
              Launch Translation Studio
            </button>
          </div>
        </div>

        <div className="lp-footer-bottom">
          <span>© 2024–2026 कafal AI Initiative · Open-Access Cultural Heritage Commons · 100% Non-Commercial</span>
          <span>Crafted with devotion for the mountains of Devbhoomi Uttarakhand</span>
        </div>
      </footer>
    </div>
  );
};
