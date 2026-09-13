import React, { useRef, useState } from 'react';
import { PageTitle } from '../components/common/PageTitle';
import { Badge } from '../components/common/Badge';
import { Button } from '../components/common/Button';

interface ManuscriptItem {
  id: string;
  title: string;
  century: string;
  medium: string;
  origin: string;
  bboxes: string[];
  transcript: string;
  translation: string;
  glyphAccuracy: number;
}

const MANUSCRIPTS: ManuscriptItem[] = [
  {
    id: 'TH-1784',
    title: 'Tehri Princely Court Grant (18th c.)',
    century: 'c. 1784 CE',
    medium: 'Birch-Bark Medium (भोजपत्र)',
    origin: 'Tehri Garhwal Royal Collection',
    bboxes: [
      '[BBox #1]: ॥ श्री बद्रीनाथ जी का चरण मा...',
      '[BBox #2]: राजा सुदर्शन शाह कु ताम्रपत्र...',
      '[BBox #3]: सवत् १८७४ चैत्र बदि...'
    ],
    transcript: '“॥ श्री बद्रीनाथ जी का चरण मा राजा सुदर्शन शाह कु ताम्रपत्र सवत् १८७४ चैत्र बदि... ग्राम मालगुजारी माफी...”',
    translation: "Garhwali Translation: 'King Sudarshan Shah copper grant offering tax exemption to temple village...'",
    glyphAccuracy: 96.2
  },
  {
    id: 'KD-1640',
    title: '17th Century Birch-Bark Kedarkhand Scroll',
    century: 'c. 1640 CE',
    medium: 'Bhojpatra Scroll · Takri & Devanagari',
    origin: 'Pauri District Sanskrit Archive',
    bboxes: [
      '[BBox #1]: श्री केदारखण्ड कथा प्रारम्भ...',
      '[BBox #2]: पर्वत राज हिमालय का महिमा वर्णन...',
      '[BBox #3]: मन्दाकिनी तट पावन क्षेत्र...'
    ],
    transcript: '“श्री केदारखण्ड कथा प्रारम्भ। पर्वत राज हिमालय का महिमा वर्णन। मन्दाकिनी तीर पवित्र भूमि...”',
    translation: "Garhwali Translation: 'Opening invocation praising the Garhwal Himalaya as sovereign of sacred mountains...'",
    glyphAccuracy: 94.8
  },
  {
    id: 'RP-1480',
    title: 'Koteshwar Mahadev Temple Stone Edict Rubbing',
    century: 'c. 1480 CE',
    medium: 'Granite Inscription Rubbing (शिलालेख)',
    origin: 'Rudraprayag Archaelogical Site',
    bboxes: [
      '[BBox #1]: ॐ नमः शिवाय। संवत् ...',
      '[BBox #2]: मन्दिर जीर्णोद्धार कत्यूर वंश...',
      '[BBox #3]: धर्मार्थ दान संकीर्तन...'
    ],
    transcript: '“ॐ नमः शिवाय। संवत् ... मन्दिर जीर्णोद्धार कत्यूर वंश दान पत्र...”',
    translation: "Garhwali Translation: 'Medieval stone inscription recording royal temple restoration and endowment...'",
    glyphAccuracy: 88.5
  }
];

interface AipanMotif {
  id: string;
  name: string;
  deva: string;
  use: string;
  symmetry: string;
  description: string;
  pattern: string[];
}

const AIPAN_MOTIFS: AipanMotif[] = [
  {
    id: 'saraswati',
    name: 'Saraswati Chowki',
    deva: 'सरस्वती चौकी',
    use: 'Vidya Arambh & Sacred Learning Rituals',
    symmetry: '16-fold radial symmetry',
    description: 'Vectorized Motif: 16-Point Sacred Lotus Chowki. Red Clay (Geru) + White Rice Paste (Biswar).',
    pattern: [
      '     ❖   ❖   ❖     ',
      '   ❖ ✹ ✹ ✹ ✹ ✹ ❖   ',
      ' ❖ ✹ ✹  कमल  ✹ ✹ ❖ ',
      '   ❖ ✹ ✹ ✹ ✹ ✹ ❖   ',
      '     ❖   ❖   ❖     '
    ]
  },
  {
    id: 'vasudhara',
    name: 'Vasudhara',
    deva: 'वसुधारा - Wealth Stream',
    use: 'Abundance & Harvest Ceremony',
    symmetry: '7-strand vertical parallel symmetry',
    description: 'Parallel continuous sacred dot-line cascade symbolizing unending Himalayan mountain spring waters.',
    pattern: [
      ' |   |   |   |   | ',
      ' •   •   •   •   • ',
      ' ✦   ✦  धारा ✦   ✦ ',
      ' •   •   •   •   • ',
      ' |   |   |   |   | '
    ]
  },
  {
    id: 'lakshmi',
    name: 'Lakshmi Padchinha',
    deva: 'चरण चिह्न - Divine Footprints',
    use: 'Deepawali & Threshold Welcome',
    symmetry: 'Bilateral reflective symmetry',
    description: 'Sacred maternal footprints welcoming prosperity and good fortune over threshold lintels.',
    pattern: [
      '     ╭──╮   ╭──╮     ',
      '    ( •• ) ( •• )    ',
      '     ╰──╯   ╰──╯     ',
      '   ❖   चरण-चिह्न   ❖   ',
      '     ───────────     '
    ]
  },
  {
    id: 'kathkuni',
    name: 'Kath-Kuni Timber Joints',
    deva: 'काठ-कुणी काष्ठकला',
    use: 'Earthquake-Resistant Mountain Architecture',
    symmetry: 'Orthogonal dovetail interlocking lattice',
    description: 'Traditional deodar wood and dry-stone masonry joinery preserving ancient vernacular architecture.',
    pattern: [
      ' ╔═════════╦═════════╗ ',
      ' ║ ▄▄▄▄▄▄▄ ║ ▄▄▄▄▄▄▄ ║ ',
      ' ╠═════════╬═════════╣ ',
      ' ║ ▄▄▄▄▄▄▄ ║ ▄▄▄▄▄▄▄ ║ ',
      ' ╚═════════╩═════════╝ '
    ]
  }
];

interface BotanicalItem {
  id: string;
  name: string;
  latin: string;
  countText: string;
  deva: string;
  note: string;
}

const FLORA_CATALOG: BotanicalItem[] = [
  {
    id: 'buransh',
    name: 'Buransh',
    deva: 'बुरांश',
    latin: 'Rhododendron arboreum',
    countText: 'Identified in 42 mountain image archives.',
    note: 'Symbol of spring folklore and traditional mountain beverage across Garhwal.'
  },
  {
    id: 'brahmakamal',
    name: 'Brahma Kamal',
    deva: 'ब्रह्मकमल',
    latin: 'Saussurea obvallata',
    countText: 'Identified in 28 alpine sanctuary scans.',
    note: 'Sacred high-altitude alpine lotus of Kedarnath & Nanda Devi sanctuaries.'
  },
  {
    id: 'kafal',
    name: 'Kafal',
    deva: 'काफल',
    latin: 'Myrica esculenta',
    countText: 'Identified in 64 village harvesting photos.',
    note: 'Wild Himalayan mountain berry celebrated in nostalgic folk songs (औंदा जांदा काफल पाका).'
  }
];

export const VisionLab: React.FC = () => {
  const [selectedMss, setSelectedMss] = useState<ManuscriptItem>(MANUSCRIPTS[0]);
  const [selectedAipan, setSelectedAipan] = useState<AipanMotif>(AIPAN_MOTIFS[0]);
  const [isScanning, setIsScanning] = useState(false);
  const [toastMessage, setToastMessage] = useState<string | null>(null);
  const [showGlyphInspector, setShowGlyphInspector] = useState(false);
  const [showFloraDrawer, setShowFloraDrawer] = useState(false);

  const fileInputRef = useRef<HTMLInputElement>(null);

  const showToast = (msg: string) => {
    setToastMessage(msg);
    setTimeout(() => setToastMessage(null), 3600);
  };

  const handleUploadScan = (file?: File) => {
    if (!file) return;
    setIsScanning(true);
    showToast(`Uploading manuscript scan: "${file.name}" (POST /api/imports)`);
    setTimeout(() => {
      setIsScanning(false);
      showToast(`Scan uploaded: 18th Century folio segmented · 3 Devanagari text bounding boxes generated`);
    }, 900);
  };

  const handleRunOcrVectorizer = () => {
    setIsScanning(true);
    showToast('Running Neural Vision ViT OCR & Aipan Vectorizer on active manuscript...');
    setTimeout(() => {
      setIsScanning(false);
      showToast('OCR complete: 96.2% glyph accuracy · 16-fold radial vector symmetry verified');
    }, 800);
  };

  const handleExportSvg = () => {
    showToast(`Artifact manifest generated: Downloading vectorized ${selectedAipan.name} (SVG & 300DPI PNG)`);
  };

  return (
    <div className="vision-lab-view" style={{ display: 'flex', flexDirection: 'column', gap: 18 }}>
      {/* Toast Banner */}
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

      {/* Screen 47 Header Row */}
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-end', flexWrap: 'wrap', gap: 12 }}>
        <div>
          <div style={{ color: 'var(--forest)', fontSize: 11, fontWeight: 700, letterSpacing: 1.2, textTransform: 'uppercase' }}>
            COMPUTER VISION & SACRED HERITAGE DIGITIZATION · SCREEN 47
          </div>
          <h1 style={{ fontSize: 24, fontWeight: 700, margin: '4px 0 6px 0', color: 'var(--ink)' }}>
            Himalayan Computer Vision & Manuscript OCR
          </h1>
          <p style={{ margin: 0, fontSize: 13, color: 'var(--muted)', maxWidth: 820, lineHeight: 1.5 }}>
            Scanning ancient birch-bark (Bhojpatra) scrolls, copper plates (Tamra Patra), temple stone edicts, and digitally preserving traditional Aipan geometric art.
          </p>
        </div>

        <div style={{ display: 'flex', gap: 10, alignItems: 'center' }}>
          <span style={{ background: 'var(--mint)', color: 'var(--forest)', fontSize: 11, fontWeight: 600, padding: '6px 12px', borderRadius: 99 }}>
            ● Neural Vision OCR v2.1 Active
          </span>

          <Button
            id="iv64IB"
            variant="secondary"
            onClick={() => fileInputRef.current?.click()}
            disabled={isScanning}
            style={{ display: 'flex', alignItems: 'center', gap: 6, fontSize: 12.5, padding: '8px 14px' }}
          >
            ⇧ Upload Manuscript Scan
          </Button>
          <input
            ref={fileInputRef}
            type="file"
            accept="image/*,.pdf"
            hidden
            onChange={(e) => handleUploadScan(e.target.files?.[0])}
          />

          <Button
            id="gVvWMJ"
            variant="primary"
            onClick={handleRunOcrVectorizer}
            disabled={isScanning}
            style={{ display: 'flex', alignItems: 'center', gap: 6, fontSize: 12.5, padding: '8px 14px' }}
          >
            👁 {isScanning ? 'Processing OCR…' : 'Run OCR & Art Vectorizer'}
          </Button>
        </div>
      </div>

      {/* Vision Telemetry Strip (Frame 47 IBlb7S) */}
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(210px, 1fr))', gap: 12 }}>
        <div style={{ background: 'var(--panel)', border: '1px solid var(--line)', borderRadius: 10, padding: 14 }}>
          <div style={{ fontSize: 10.5, fontWeight: 700, color: 'var(--muted)', textTransform: 'uppercase', marginBottom: 4 }}>
            HISTORICAL PAGES SCANNED
          </div>
          <div style={{ fontSize: 20, fontWeight: 700, color: 'var(--ink)' }}>1,840 Folios</div>
          <div style={{ fontSize: 11, color: 'var(--muted)', marginTop: 2 }}>Tehri archives & Almora temple collections</div>
        </div>

        <div style={{ background: 'var(--panel)', border: '1px solid var(--line)', borderRadius: 10, padding: 14 }}>
          <div style={{ fontSize: 10.5, fontWeight: 700, color: 'var(--muted)', textTransform: 'uppercase', marginBottom: 4 }}>
            HISTORICAL SCRIPTS SUPPORTED
          </div>
          <div style={{ fontSize: 20, fontWeight: 700, color: 'var(--ink)' }}>3 Scripts</div>
          <div style={{ fontSize: 11, color: 'var(--muted)', marginTop: 2 }}>Old Devanagari, Takri / Jaunsari, Sharda</div>
        </div>

        <div style={{ background: 'var(--panel)', border: '1px solid var(--line)', borderRadius: 10, padding: 14 }}>
          <div style={{ fontSize: 10.5, fontWeight: 700, color: 'var(--muted)', textTransform: 'uppercase', marginBottom: 4 }}>
            OCR GLYPH ACCURACY
          </div>
          <div style={{ fontSize: 20, fontWeight: 700, color: 'var(--forest)' }}>96.2% Accuracy</div>
          <div style={{ fontSize: 11, color: 'var(--forest)', marginTop: 2 }}>Zero hallucination on faded birch-bark</div>
        </div>

        <div style={{ background: 'var(--panel)', border: '1px solid var(--line)', borderRadius: 10, padding: 14 }}>
          <div style={{ fontSize: 10.5, fontWeight: 700, color: 'var(--muted)', textTransform: 'uppercase', marginBottom: 4 }}>
            AIPAN MOTIFS CATALOGED
          </div>
          <div style={{ fontSize: 20, fontWeight: 700, color: 'var(--ink)' }}>128 Motifs</div>
          <div style={{ fontSize: 11, color: 'var(--muted)', marginTop: 2 }}>Chowki, Vasudhara, Lakshmi Padchinha</div>
        </div>
      </div>

      {/* 3-Column Vision Body Row (Frame 47 HOQCqk) */}
      <div style={{ display: 'grid', gridTemplateColumns: '380px minmax(0, 1.4fr) 300px', gap: 16 }}>
        {/* Column 1: Ancient Manuscript OCR Panel (JuD1K2) */}
        <div style={{ background: 'var(--panel)', border: '1px solid var(--line)', borderRadius: 12, padding: 18, display: 'flex', flexDirection: 'column', gap: 12 }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
            <span style={{ fontSize: 14, fontWeight: 700, color: 'var(--ink)' }}>Ancient Manuscript OCR</span>
            <span style={{ background: 'var(--surface-alt)', border: '1px solid var(--line)', color: 'var(--ink)', fontSize: 11, fontWeight: 600, padding: '3px 8px', borderRadius: 6 }}>
              Bhojpatra #{selectedMss.id}
            </span>
          </div>

          <p style={{ margin: 0, fontSize: 12, color: 'var(--muted)', lineHeight: 1.4 }}>
            Neural vision pipeline segments, cleans, and transcribes faded birch-bark scrolls and copper plates.
          </p>

          {/* Manuscript Selector */}
          <div style={{ display: 'flex', gap: 6 }}>
            {MANUSCRIPTS.map((m) => (
              <button
                key={m.id}
                onClick={() => setSelectedMss(m)}
                style={{
                  flex: 1,
                  padding: '6px 4px',
                  borderRadius: 6,
                  border: '1px solid var(--line)',
                  background: selectedMss.id === m.id ? 'var(--forest)' : 'var(--bg)',
                  color: selectedMss.id === m.id ? '#fff' : 'var(--muted)',
                  fontSize: 11,
                  fontWeight: 600,
                  cursor: 'pointer'
                }}
              >
                {m.id}
              </button>
            ))}
          </div>

          {/* Scan Preview Box */}
          <div style={{ background: 'var(--bg)', border: '1px solid var(--line)', borderRadius: 8, padding: 12, display: 'flex', flexDirection: 'column', gap: 8 }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: 11.5 }}>
              <strong style={{ color: 'var(--ink)' }}>{selectedMss.title}</strong>
              <span style={{ color: 'var(--forest)' }}>{selectedMss.medium}</span>
            </div>

            {/* Visual Bounding Boxes */}
            <div style={{ background: 'var(--panel)', border: '1px dashed var(--forest)', borderRadius: 6, padding: 10, display: 'flex', flexDirection: 'column', gap: 6 }}>
              {selectedMss.bboxes.map((bbox, idx) => (
                <div key={idx} className="devanagari" style={{ fontSize: 12, color: 'var(--amber)', fontFamily: 'monospace' }}>
                  {bbox}
                </div>
              ))}
            </div>
            <div style={{ fontSize: 11, color: 'var(--muted)' }}>
              Origin: {selectedMss.origin} · Glyph accuracy: <b>{selectedMss.glyphAccuracy}%</b>
            </div>
          </div>

          {/* Neural Unicode Transcription */}
          <div>
            <div style={{ fontSize: 12, fontWeight: 700, color: 'var(--ink)', marginBottom: 6 }}>
              Neural Unicode Transcription:
            </div>
            <div style={{ background: 'var(--bg)', border: '1px solid var(--line)', borderRadius: 8, padding: 12, display: 'flex', flexDirection: 'column', gap: 6 }}>
              <p className="devanagari" style={{ margin: 0, fontSize: 13.5, lineHeight: 1.6, color: 'var(--ink)' }}>
                {selectedMss.transcript}
              </p>
              <p style={{ margin: 0, fontSize: 11, color: 'var(--muted)', lineHeight: 1.4 }}>
                {selectedMss.translation}
              </p>
            </div>
          </div>

          {/* OCR Actions */}
          <div style={{ display: 'flex', gap: 8, marginTop: 'auto', paddingTop: 8 }}>
            <Button
              id="I8d3U5"
              variant="primary"
              onClick={() => showToast(`Folio #${selectedMss.id} verified and queued for Training Corpus (POST /api/corpus/records)`)}
              style={{ flex: 1, fontSize: 12, padding: '8px 10px' }}
            >
              ✓ Add to Training Corpus
            </Button>
            <Button
              id="4uHdjM"
              variant="secondary"
              onClick={() => setShowGlyphInspector(true)}
              style={{ fontSize: 12, padding: '8px 10px' }}
            >
              👁 Inspect Glyphs
            </Button>
          </div>
        </div>

        {/* Column 2: Aipan Sacred Art & Architectural Lab (ek4hMq) */}
        <div style={{ background: 'var(--panel)', border: '1.5px solid var(--forest)', borderRadius: 12, padding: 18, display: 'flex', flexDirection: 'column', gap: 14 }}>
          {/* Header */}
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: 8 }}>
              <span style={{ fontSize: 16, color: 'var(--forest)' }}>❖</span>
              <span style={{ fontSize: 15, fontWeight: 700, color: 'var(--ink)' }}>
                Aipan Sacred Art & Architectural Lab
              </span>
            </div>
            <Badge tone="green">Geru & Biswar Synthesis</Badge>
          </div>

          {/* Art Selector Tabs */}
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(4, 1fr)', gap: 6 }}>
            {AIPAN_MOTIFS.map((a) => (
              <button
                key={a.id}
                onClick={() => setSelectedAipan(a)}
                style={{
                  padding: '7px 8px',
                  borderRadius: 6,
                  border: '1px solid var(--line)',
                  background: selectedAipan.id === a.id ? 'var(--forest)' : 'var(--bg)',
                  color: selectedAipan.id === a.id ? '#fff' : 'var(--ink)',
                  fontSize: 11,
                  fontWeight: selectedAipan.id === a.id ? 700 : 500,
                  cursor: 'pointer',
                  textAlign: 'center'
                }}
              >
                {a.name.split(' ')[0]}
              </button>
            ))}
          </div>

          {/* Aipan Canvas Box (Authentic Terracotta Geru Red + White Rice Paste) */}
          <div
            style={{
              background: '#9e3223',
              color: '#fff',
              borderRadius: 10,
              padding: 18,
              display: 'flex',
              flexDirection: 'column',
              gap: 12
            }}
          >
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', borderBottom: '1px solid rgba(255,255,255,0.2)', paddingBottom: 8 }}>
              <span style={{ fontSize: 13, fontWeight: 700 }}>
                {selectedAipan.description.split('.')[0]}
              </span>
              <span style={{ fontSize: 11, color: '#ffd4ce' }}>
                Geru Red + Biswar White
              </span>
            </div>

            {/* Geometric Vector ASCII / Canvas Graphic */}
            <div
              style={{
                background: 'rgba(0,0,0,0.15)',
                borderRadius: 8,
                padding: '20px 0',
                display: 'flex',
                flexDirection: 'column',
                alignItems: 'center',
                justifyContent: 'center',
                fontFamily: 'monospace',
                fontSize: 15,
                lineHeight: 1.6,
                letterSpacing: 2,
                color: '#fff'
              }}
            >
              {selectedAipan.pattern.map((line, idx) => (
                <div key={idx}>{line}</div>
              ))}
            </div>

            <div style={{ fontSize: 11.5, lineHeight: 1.5, color: '#ffedea' }}>
              <b>Symmetry Verification:</b> {selectedAipan.symmetry} validated. Generates clean SVG paths from hand-drawn village floor sketches.
            </div>
          </div>

          {/* Aipan Action Bar (uuATa2) */}
          <div style={{ background: 'var(--surface-alt)', border: '1px solid var(--line)', borderRadius: 8, padding: 12, display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginTop: 'auto' }}>
            <div>
              <div style={{ fontSize: 12, fontWeight: 600, color: 'var(--ink)' }}>
                Aipan Generative Vector Asset: Ready for printing, textiles & digital media
              </div>
              <div style={{ fontSize: 10.5, color: 'var(--muted)' }}>
                Preserves women's traditional ritual geometry across Kumaon & Garhwal
              </div>
            </div>

            <Button
              id="0BO74I"
              variant="primary"
              onClick={handleExportSvg}
              style={{ fontSize: 12, padding: '7px 14px' }}
            >
              ⬇ Export SVG & High-Res PNG
            </Button>
          </div>
        </div>

        {/* Column 3: Botanical & Heritage Classifier Panel (uoXjoD) */}
        <div style={{ background: 'var(--panel)', border: '1px solid var(--line)', borderRadius: 12, padding: 18, display: 'flex', flexDirection: 'column', gap: 14 }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
            <span style={{ fontSize: 14, fontWeight: 700, color: 'var(--ink)' }}>Himalayan Vision Classifier</span>
            <Badge tone="green">Flora & Heritage</Badge>
          </div>

          {/* Botanical Cards */}
          <div style={{ display: 'flex', flexDirection: 'column', gap: 10, maxHeight: 420, overflowY: 'auto' }}>
            {FLORA_CATALOG.map((f) => (
              <div key={f.id} style={{ background: 'var(--bg)', border: '1px solid var(--line)', borderRadius: 8, padding: 12 }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'baseline' }}>
                  <strong className="devanagari" style={{ fontSize: 13, color: 'var(--forest)' }}>
                    {f.name} ({f.deva})
                  </strong>
                </div>
                <div style={{ fontSize: 11, fontFamily: 'monospace', color: 'var(--muted)', marginTop: 2 }}>
                  {f.latin}
                </div>
                <p style={{ margin: '6px 0 0 0', fontSize: 11, color: 'var(--ink)', lineHeight: 1.4 }}>
                  {f.note}
                </p>
                <span style={{ fontSize: 10, color: 'var(--teal)', display: 'block', marginTop: 4 }}>
                  {f.countText}
                </span>
              </div>
            ))}
          </div>

          {/* Action Explore */}
          <div style={{ marginTop: 'auto', paddingTop: 8 }}>
            <Button
              id="7vgaWT"
              variant="secondary"
              onClick={() => setShowFloraDrawer(true)}
              style={{ width: '100%', fontSize: 12, padding: '8px 12px' }}
            >
              📖 Explore Heritage Flora Catalog →
            </Button>
          </div>
        </div>
      </div>

      {/* DRAWER / MODAL: Inspect Glyphs (4uHdjM) */}
      {showGlyphInspector && (
        <div
          role="dialog"
          aria-modal="true"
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
          onClick={() => setShowGlyphInspector(false)}
        >
          <div
            style={{
              background: 'var(--panel)',
              border: '1px solid var(--line)',
              borderRadius: 14,
              width: '100%',
              maxWidth: 520,
              padding: 24,
              display: 'flex',
              flexDirection: 'column',
              gap: 16
            }}
            onClick={(e) => e.stopPropagation()}
          >
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
              <h2 style={{ fontSize: 18, fontWeight: 700, margin: 0, color: 'var(--ink)' }}>
                Glyph Inspector: Folio #{selectedMss.id}
              </h2>
              <button
                onClick={() => setShowGlyphInspector(false)}
                style={{ background: 'none', border: 'none', fontSize: 18, cursor: 'pointer', color: 'var(--muted)' }}
              >
                ✕
              </button>
            </div>

            <p style={{ margin: 0, fontSize: 13, color: 'var(--muted)' }}>
              Confidence breakdown per character segment using Vision Transformer ViT:
            </p>

            <div style={{ display: 'grid', gridTemplateColumns: 'repeat(4, 1fr)', gap: 10 }}>
              <div style={{ background: 'var(--bg)', padding: 10, borderRadius: 6, textAlign: 'center', border: '1px solid var(--line)' }}>
                <span className="devanagari" style={{ fontSize: 24, fontWeight: 700, color: 'var(--forest)' }}>श्री</span>
                <span style={{ display: 'block', fontSize: 11, color: 'var(--forest)', fontWeight: 600 }}>98.8%</span>
              </div>
              <div style={{ background: 'var(--bg)', padding: 10, borderRadius: 6, textAlign: 'center', border: '1px solid var(--line)' }}>
                <span className="devanagari" style={{ fontSize: 24, fontWeight: 700, color: 'var(--forest)' }}>बद्री</span>
                <span style={{ display: 'block', fontSize: 11, color: 'var(--forest)', fontWeight: 600 }}>97.2%</span>
              </div>
              <div style={{ background: 'var(--bg)', padding: 10, borderRadius: 6, textAlign: 'center', border: '1px solid var(--line)' }}>
                <span className="devanagari" style={{ fontSize: 24, fontWeight: 700, color: 'var(--forest)' }}>नाथ</span>
                <span style={{ display: 'block', fontSize: 11, color: 'var(--forest)', fontWeight: 600 }}>95.9%</span>
              </div>
              <div style={{ background: 'var(--bg)', padding: 10, borderRadius: 6, textAlign: 'center', border: '1px solid var(--line)' }}>
                <span className="devanagari" style={{ fontSize: 24, fontWeight: 700, color: 'var(--amber)' }}>ताम्र</span>
                <span style={{ display: 'block', fontSize: 11, color: 'var(--amber)', fontWeight: 600 }}>89.4%</span>
              </div>
            </div>

            <div style={{ display: 'flex', justifyContent: 'flex-end', marginTop: 8 }}>
              <Button variant="primary" onClick={() => setShowGlyphInspector(false)}>
                Done Inspecting
              </Button>
            </div>
          </div>
        </div>
      )}

      {/* DRAWER: Heritage Flora Catalog (7vgaWT) */}
      {showFloraDrawer && (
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
          onClick={() => setShowFloraDrawer(false)}
        >
          <div
            style={{
              width: '100%',
              maxWidth: 520,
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
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', borderBottom: '1px solid var(--line)', paddingBottom: 12 }}>
              <h3 style={{ margin: 0, fontSize: 18, fontWeight: 700, color: 'var(--ink)' }}>Heritage Flora Catalog</h3>
              <Button variant="secondary" onClick={() => setShowFloraDrawer(false)} style={{ fontSize: 12 }}>
                ✕ Close
              </Button>
            </div>

            <div style={{ fontSize: 13, lineHeight: 1.6, color: 'var(--ink)', display: 'flex', flexDirection: 'column', gap: 12 }}>
              <p>
                The Himalayan Computer Vision pipeline automatically links botanical specimens in photography and manuscript illustrations to Garhwali folk taxonomy.
              </p>
              {FLORA_CATALOG.map((f) => (
                <div key={f.id} style={{ background: 'var(--bg)', padding: 12, borderRadius: 8, border: '1px solid var(--line)' }}>
                  <div style={{ fontWeight: 700, color: 'var(--forest)' }}>{f.name} ({f.deva}) — {f.latin}</div>
                  <div style={{ fontSize: 12, color: 'var(--muted)', marginTop: 4 }}>{f.note}</div>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}
    </div>
  );
};
