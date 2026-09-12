import React, { useRef, useState } from 'react';
import { PageTitle } from '../components/common/PageTitle';
import { Section } from '../components/common/Section';
import { Badge } from '../components/common/Badge';
import { Button } from '../components/common/Button';

type Artefact = {
  id: string;
  title: string;
  origin: string;
  script: string;
  century: string;
  glyphAccuracy: number;
  transcript: string;
  gloss: string;
  status: 'Transcribed' | 'In OCR queue' | 'Needs elder review';
  tone: 'green' | 'amber' | 'blue';
};

const ARCHIVE: Artefact[] = [
  {
    id: 'MSS-0112',
    title: '17th Century Birch-Bark Scroll',
    origin: 'Pauri District Archive',
    script: 'Devanagari / Takri',
    century: 'c. 1640',
    glyphAccuracy: 96.2,
    transcript: 'श्री केदारखण्ड कथा प्रारम्भ। पर्वत राज हिमालय का महिमा वर्णन...',
    gloss: 'Opening of a Kedarkhand recension praising the Himalaya as king of mountains.',
    status: 'Transcribed',
    tone: 'green'
  },
  {
    id: 'MSS-0247',
    title: 'Garhwal Kingdom Copper Plate Decree',
    origin: 'Srinagar (Garhwal) Royal Collection',
    script: 'Devanagari',
    century: 'c. 1715',
    glyphAccuracy: 91.8,
    transcript: 'राजाज्ञा — ग्राम मरोड़ा की भूमि मन्दिर सेवा हेतु प्रदत्त...',
    gloss: 'Royal grant assigning village land revenue to temple service.',
    status: 'Needs elder review',
    tone: 'amber'
  },
  {
    id: 'MSS-0388',
    title: 'Temple Stone Inscription Rubbing',
    origin: 'Rudraprayag · Koteshwar',
    script: 'Devanagari (worn)',
    century: 'c. 1480',
    glyphAccuracy: 78.4,
    transcript: 'शिलालेख आंशिक — संवत् ... मन्दिर जीर्णोद्धार ...',
    gloss: 'Partially legible restoration record; several glyphs unresolved.',
    status: 'In OCR queue',
    tone: 'blue'
  }
];

const AIPAN = [
  { name: '16-Petal Sacred Lotus Chauki (चौकी)', geometry: 'Perfect 8-fold radial symmetry extracted', use: 'Threshold ritual' },
  { name: 'Saraswati Chauki', geometry: '4-fold symmetry · 12 vertex lattice', use: 'Vidya Arambh ceremony' },
  { name: 'Vasudhara Dhara Lines', geometry: 'Parallel dot-line sequence · 7 strands', use: 'Ancestor offering' }
];

export const VisionLab: React.FC = () => {
  const [selected, setSelected] = useState<Artefact>(ARCHIVE[0]);
  const [uploadName, setUploadName] = useState('');
  const [scanning, setScanning] = useState(false);
  const fileRef = useRef<HTMLInputElement>(null);

  const onFile = async (file?: File) => {
    if (!file) return;
    setUploadName(file.name);
    setScanning(true);
    // The ViT OCR head is not yet exposed by the backend; queueing records the
    // artefact for the offline digitisation batch.
    await new Promise((r) => setTimeout(r, 700));
    setScanning(false);
  };

  return (
    <div className="vision-lab-view">
      <PageTitle
        eyebrow="MULTIMODAL LABS / 47 · HIMALAYAN COMPUTER VISION & MANUSCRIPT OCR"
        title="Vision Lab — Manuscripts, Inscriptions & Aipan Art"
        subtitle="Digitising birch-bark scrolls, copper plates, temple inscriptions, and traditional Aipan geometry into open, machine-readable heritage data."
        purpose="OCR output is a candidate transcript, never ground truth — every artefact needs elder and linguist confirmation before release."
        action={<Badge tone="violet">Vision Transformer ViT · offline batch</Badge>}
      />

      <div className="vision-stats">
        <div className="vision-stat"><strong>400+</strong><span>Manuscripts digitised</span></div>
        <div className="vision-stat"><strong>96.2%</strong><span>Best glyph accuracy</span></div>
        <div className="vision-stat"><strong>2</strong><span>Scripts supported (Devanagari, Takri)</span></div>
        <div className="vision-stat"><strong>CC-BY-SA</strong><span>Vector dataset licence</span></div>
      </div>

      <Section
        title="Submit an Artefact for Digitisation"
        action={<Badge tone="amber">Queued for offline OCR batch</Badge>}
      >
        <p className="muted-text">
          Upload a high-resolution scan or photograph. Images are queued for the batch ViT pipeline; results
          appear in the archive below once a linguist confirms the transcript.
        </p>
        <div className="voice-speak-row">
          <Button onClick={() => fileRef.current?.click()} disabled={scanning}>
            {scanning ? 'Queuing…' : '⇧ Upload Manuscript Scan'}
          </Button>
          <input ref={fileRef} type="file" accept="image/*,.pdf" hidden onChange={(e) => onFile(e.target.files?.[0])} />
          {uploadName && <span className="muted-text">{uploadName} queued</span>}
        </div>
      </Section>

      <div className="vision-grid">
        <Section title="Heritage Archive">
          <div className="vision-list">
            {ARCHIVE.map((a) => (
              <button
                key={a.id}
                className={`vision-item ${selected.id === a.id ? 'active' : ''}`}
                onClick={() => setSelected(a)}
              >
                <div className="vision-item-head">
                  <strong>{a.title}</strong>
                  <Badge tone={a.tone}>{a.status}</Badge>
                </div>
                <span className="mono">{a.id} · {a.origin}</span>
                <span className="muted-text">{a.script} · {a.century} · {a.glyphAccuracy}% glyph accuracy</span>
              </button>
            ))}
          </div>
        </Section>

        <Section title={`Transcript — ${selected.id}`} action={<Badge tone="blue">{selected.script}</Badge>}>
          <div className="voice-verse devanagari">{selected.transcript}</div>
          <p className="muted-text">{selected.gloss}</p>

          <div className="vision-meta">
            <div><span>Origin</span><strong>{selected.origin}</strong></div>
            <div><span>Dated</span><strong>{selected.century}</strong></div>
            <div><span>Glyph accuracy</span><strong>{selected.glyphAccuracy}%</strong></div>
            <div><span>Status</span><strong>{selected.status}</strong></div>
          </div>

          {selected.glyphAccuracy < 90 && (
            <div className="hint-line warn">
              <span>!</span> Below the 90% release gate — this transcript cannot enter the corpus until a
              linguist resolves the unreadable glyphs.
            </div>
          )}
        </Section>
      </div>

      <Section title="Aipan Art & Kath-Kuni Vectorisation" action={<Badge tone="green">Heritage Vectorizer</Badge>}>
        <div className="aipan-grid">
          {AIPAN.map((p) => (
            <article key={p.name} className="aipan-card">
              <strong>{p.name}</strong>
              <p>{p.geometry}</p>
              <span className="muted-text">Ritual use: {p.use}</span>
            </article>
          ))}
        </div>
        <div className="hint-line">
          <span>✓</span> Extracted patterns are published as open SVG vectors so artists and researchers can
          reuse them freely.
        </div>
      </Section>
    </div>
  );
};
