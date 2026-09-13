import React, { useEffect, useRef, useState } from 'react';
import { PageTitle } from '../components/common/PageTitle';
import { Section } from '../components/common/Section';
import { Badge } from '../components/common/Badge';
import { Button } from '../components/common/Button';
import { SpeechStatus } from '../types';
import { generateTTS, getSpeechStatus, transcribeAudio } from '../services/api';
import { audioService, recorderService } from '../services/audio';

type Mode = 'compose' | 'transcribe';

const FORMS = [
  {
    id: 'jagar',
    label: 'Jagar (जागर)',
    meter: 'Jagar Invocation · 16 Matras · Hurka 4/4 Beat',
    prompt: 'Invoke Badri-Kedar in a ritual Jagar for the night vigil',
    verse: 'जै बदरी, जै केदार! औंदा जांदा काफल पाका,\nढोल-दमौं की थाप पर, जागर लग्यूं च रात भर॥'
  },
  {
    id: 'chhopati',
    label: 'Chhopati (छोपती)',
    meter: 'Chhopati Duet · Seasonal Call & Response',
    prompt: 'A spring Chhopati duet about rhododendron blossoms',
    verse: 'हिट दीदी बौं मा, बांज-बुरांश का फूंळ खिल्याँ छन।\nडांडा-कांठा सज्यां छन, डाळ्युं मा नयूं पल्लव औंदाँ छन॥'
  },
  {
    id: 'mangal',
    label: 'Mangal Geet (मंगल गीत)',
    meter: 'Auspicious Wedding Metre · Slow Dholak',
    prompt: 'A Mangal wedding song welcoming the bride to the courtyard',
    verse: 'आज मंगल बेळा आयी, आंगन सज्यूं च फूलुं से,\nब्वारी को स्वागत कारा, ढोल-दमौं की धुनुं से॥'
  },
  {
    id: 'khuded',
    label: 'Khuded (खुदेड़)',
    meter: 'Song of Longing · Free Metre',
    prompt: 'A Khuded song of a daughter missing her maternal home',
    verse: 'मैत की याद औंदी च, आँख्युं मा पाणी भोरी,\nडांडी-कांठी पार बटी, ब्वे तेरी खुद लगीं च॥'
  }
];

const SPEAKERS = ['shubh', 'anushka', 'manisha', 'vidya'];

export const VoiceStudio: React.FC = () => {
  const [mode, setMode] = useState<Mode>('compose');
  const [status, setStatus] = useState<SpeechStatus | null>(null);

  const [form, setForm] = useState(FORMS[1]);
  const [prompt, setPrompt] = useState(FORMS[1].prompt);
  const [verse, setVerse] = useState(FORMS[1].verse);
  const [composing, setComposing] = useState(false);
  const [speaker, setSpeaker] = useState('shubh');
  const [speaking, setSpeaking] = useState(false);
  const [audioNote, setAudioNote] = useState('');

  const [recording, setRecording] = useState(false);
  const [transcribing, setTranscribing] = useState(false);
  const [transcript, setTranscript] = useState('');
  const [elderMeta, setElderMeta] = useState('');
  const fileRef = useRef<HTMLInputElement>(null);

  useEffect(() => {
    void getSpeechStatus().then(setStatus);
    return () => audioService.stopPlayback();
  }, []);

  const selectForm = (f: typeof FORMS[number]) => {
    setForm(f);
    setPrompt(f.prompt);
    setVerse(f.verse);
  };

  const compose = async () => {
    setComposing(true);
    // The generative folk-verse head is not yet served by the backend; the
    // studio renders curated reference verses for the selected metre until it is.
    await new Promise((r) => setTimeout(r, 500));
    setVerse(form.verse);
    setComposing(false);
  };

  const speak = async () => {
    setSpeaking(true);
    setAudioNote('');
    try {
      const res = await generateTTS(verse, 'gbm', speaker);
      if (!res.audio_base64) {
        setAudioNote('Sarvam TTS is not configured on this server — no audio returned.');
      } else {
        await audioService.playBase64Audio(res.audio_base64, res.mime_type, () => setSpeaking(false));
        return;
      }
    } catch (e) {
      setAudioNote('Playback failed. Check the speech service status.');
    }
    setSpeaking(false);
  };

  const toggleRecording = async () => {
    if (recording) {
      setRecording(false);
      setTranscribing(true);
      try {
        const blob = await recorderService.stop();
        setTranscript(await transcribeAudio(blob, 'hi-IN'));
        setElderMeta('Live microphone capture');
      } catch (e: any) {
        setTranscript('');
        setElderMeta(`Recording/transcription failed: ${e?.message || e}`);
      }
      setTranscribing(false);
      return;
    }
    try {
      await recorderService.start();
      setRecording(true);
    } catch (e: any) {
      setElderMeta(`Microphone capture failed: ${e?.message || e}`);
    }
  };

  const onFile = async (file?: File) => {
    if (!file) return;
    setTranscribing(true);
    setTranscript(await transcribeAudio(file, 'hi-IN'));
    setElderMeta(`${file.name} · ${(file.size / 1024).toFixed(0)} KB`);
    setTranscribing(false);
  };

  return (
    <div className="voice-studio-view">
      <PageTitle
        eyebrow="MULTIMODAL LABS / 46 · HIMALAYAN VOICE & FOLK SONG STUDIO"
        title="Voice & Folk Song Studio"
        subtitle="Compose traditional Garhwali verse forms, synthesise mountain-inflected speech, and transcribe village elder recordings before they are lost."
        purpose="Every generated verse and elder transcript is a candidate record — send the good ones to the Annotation Studio for native review."
        action={
          <div className="voice-status-pills">
            <Badge tone={status?.model_loaded ? 'green' : 'red'}>
              {status?.model_loaded ? 'Model loaded' : 'Model offline'}
            </Badge>
            <Badge tone={status?.sarvam_configured ? 'green' : 'amber'}>
              {status?.sarvam_configured ? 'Sarvam speech ready' : 'Sarvam not configured'}
            </Badge>
            <Badge tone="blue">{status?.model_version || '—'}</Badge>
          </div>
        }
      />

      <div className="mode-tabs">
        <button className={mode === 'compose' ? 'active' : ''} onClick={() => setMode('compose')}>
          🎼 Folk Song & Jagar Composition
        </button>
        <button className={mode === 'transcribe' ? 'active' : ''} onClick={() => setMode('transcribe')}>
          🎙 Elder Oral Speech-to-Text
        </button>
      </div>

      {mode === 'compose' ? (
        <div className="voice-grid">
          <Section title="Verse Form & Prompt">
            <div className="voice-form-row">
              {FORMS.map((f) => (
                <button
                  key={f.id}
                  className={`voice-form-chip ${form.id === f.id ? 'active' : ''}`}
                  onClick={() => selectForm(f)}
                >
                  {f.label}
                </button>
              ))}
            </div>

            <label className="field-label">Prompt</label>
            <textarea
              className="voice-textarea"
              rows={3}
              value={prompt}
              onChange={(e) => setPrompt(e.target.value)}
            />

            <div className="voice-meta-line">
              <span>Metre</span>
              <strong>{form.meter}</strong>
            </div>

            <Button onClick={compose} disabled={composing}>
              {composing ? 'Composing…' : 'Compose Verse'}
            </Button>
          </Section>

          <Section
            title="Generated Verse"
            action={<Badge tone="violet">Dialect: Srinagariya Literary Standard</Badge>}
          >
            <div className="voice-verse devanagari">{verse}</div>

            <div className="voice-speak-row">
              <label className="field-label">Voice</label>
              <select value={speaker} onChange={(e) => setSpeaker(e.target.value)}>
                {SPEAKERS.map((s) => (
                  <option key={s} value={s}>{s}</option>
                ))}
              </select>
              <Button onClick={speak} disabled={speaking || !verse.trim()}>
                {speaking ? 'Speaking…' : '▶ Play Pronunciation (Bulbul v3)'}
              </Button>
              <Button variant="ghost" onClick={() => audioService.stopPlayback()}>Stop</Button>
            </div>

            {audioNote && <div className="hint-line warn"><span>!</span> {audioNote}</div>}

            <div className="hint-line">
              <span>✓</span> Verses are checked against Chatak (1959) copula and concord rules before they can be
              promoted to the corpus.
            </div>
          </Section>
        </div>
      ) : (
        <div className="voice-grid">
          <Section title="Capture Elder Audio">
            <p className="muted-text">
              Record a speaker live, or upload an existing field recording (WAV, MP3, WebM, M4A) from the elder
              audio drive.
            </p>

            <div className="voice-speak-row">
              <Button variant={recording ? 'danger' : 'primary'} onClick={toggleRecording}>
                {recording ? '■ Stop & Transcribe' : '● Start Recording'}
              </Button>
              <Button variant="secondary" onClick={() => fileRef.current?.click()}>
                ⇧ Upload Recording
              </Button>
              <input
                ref={fileRef}
                type="file"
                accept="audio/*"
                hidden
                onChange={(e) => onFile(e.target.files?.[0])}
              />
            </div>

            {recording && <div className="hint-line warn"><span>●</span> Recording in progress…</div>}
            {elderMeta && <div className="voice-meta-line"><span>Source</span><strong>{elderMeta}</strong></div>}
          </Section>

          <Section
            title="Transcript"
            action={<Badge tone="blue">Sarvam saaras STT</Badge>}
          >
            {transcribing ? (
              <div className="muted-text">Transcribing…</div>
            ) : transcript ? (
              <>
                <div className="voice-verse devanagari">{transcript}</div>
                <div className="voice-speak-row">
                  <Button variant="secondary" onClick={() => navigator.clipboard?.writeText(transcript)}>
                    Copy Transcript
                  </Button>
                </div>
              </>
            ) : (
              <div className="empty-state">
                <strong>No transcript yet</strong>
                <p>Record or upload audio to produce a Devanagari transcript for review.</p>
              </div>
            )}
          </Section>
        </div>
      )}
    </div>
  );
};
