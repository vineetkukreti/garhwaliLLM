import React, { useState } from 'react';
import { LIVE_SPACE_CONFIG } from '../../config/space';

interface ApiDocsModalProps {
  isOpen: boolean;
  onClose: () => void;
}

export const ApiDocsModal: React.FC<ApiDocsModalProps> = ({ isOpen, onClose }) => {
  const [activeTab, setActiveTab] = useState<'python' | 'js' | 'curl'>('python');
  const [copied, setCopied] = useState(false);

  if (!isOpen) return null;

  const endpointUrl = LIVE_SPACE_CONFIG.url;

  const pythonSnippet = `from gradio_client import Client

# Connect to the live Kafal AI translation endpoint
client = Client("${endpointUrl}")

result = client.predict(
    input_text="किताब मेज़ पर रखी है।",
    direction="Hindi to Garhwali (हिन्दी ➔ गढ़वाली)",
    num_beams=4,
    repetition_penalty=1.3,
    api_name="/translate_text",
)

# Output is a tuple: (translation, latency, quality_note)
translation, latency, quality = result
print(f"Translation: {translation}")
print(f"Latency:     {latency}")
print(f"Quality:     {quality}")
`;

  const jsSnippet = `// npm install @gradio/client
import { Client } from "@gradio/client";

const client = await Client.connect("${endpointUrl}");
const result = await client.predict("/translate_text", {
  input_text: "किताब मेज़ पर रखी है।",
  direction: "Hindi to Garhwali (हिन्दी ➔ गढ़वाली)",
  num_beams: 4,
  repetition_penalty: 1.3,
});

console.log("Translation Output:", result.data[0]);
console.log("Inference Latency:", result.data[1]);
console.log("Linguistic Quality:", result.data[2]);
`;

  const curlSnippet = `curl -X POST "${endpointUrl}/gradio_api/call/translate_text" \\
  -H "Content-Type: application/json" \\
  -d '{
    "data": [
      "किताब मेज़ पर रखी है।",
      "Hindi to Garhwali (हिन्दी ➔ गढ़वाली)",
      4,
      1.3
    ]
  }'
`;

  const getCurrentCode = () => {
    switch (activeTab) {
      case 'python':
        return pythonSnippet;
      case 'js':
        return jsSnippet;
      case 'curl':
        return curlSnippet;
    }
  };

  const handleCopy = () => {
    navigator.clipboard?.writeText(getCurrentCode());
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  };

  return (
    <div
      className="feedback-modal-overlay"
      style={{
        position: 'fixed',
        top: 0,
        left: 0,
        right: 0,
        bottom: 0,
        backgroundColor: 'rgba(15, 23, 42, 0.65)',
        backdropFilter: 'blur(4px)',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        zIndex: 9999,
        padding: '20px',
      }}
      onClick={onClose}
    >
      <div
        className="feedback-modal-card"
        style={{
          background: 'var(--c-surface, #ffffff)',
          color: 'var(--c-text, #1e293b)',
          borderRadius: '16px',
          maxWidth: '740px',
          width: '100%',
          maxHeight: '90vh',
          overflowY: 'auto',
          boxShadow: '0 25px 50px -12px rgba(0, 0, 0, 0.25)',
          border: '1px solid rgba(226, 232, 240, 0.8)',
          padding: '28px',
        }}
        onClick={(e) => e.stopPropagation()}
      >
        {/* Modal Header */}
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: '16px' }}>
          <div>
            <div style={{ display: 'flex', alignItems: 'center', gap: '8px', marginBottom: '4px' }}>
              <span style={{ fontSize: '11px', fontWeight: 700, padding: '3px 8px', borderRadius: '6px', background: '#e0e7ff', color: '#4338ca' }}>
                LIVE MODEL API
              </span>
              <span style={{ fontSize: '11px', color: '#64748b' }}>v4.0 Production (mT5-small)</span>
            </div>
            <h2 style={{ fontSize: '20px', fontWeight: 700, margin: 0, color: 'var(--c-heading, #0f172a)' }}>
              ⚡ Use via Python / REST API
            </h2>
            <p style={{ margin: '4px 0 0', fontSize: '13px', color: '#64748b' }}>
              Interact programmatically with the live Garhwali ↔ Hindi translation endpoint.
            </p>
          </div>
          <button
            onClick={onClose}
            style={{
              background: 'transparent',
              border: 'none',
              fontSize: '22px',
              cursor: 'pointer',
              color: '#94a3b8',
              padding: '4px 8px',
              lineHeight: 1,
            }}
          >
            ✕
          </button>
        </div>

        {/* Live Endpoint Pill */}
        <div style={{ background: '#f8fafc', border: '1px solid #e2e8f0', borderRadius: '8px', padding: '10px 14px', marginBottom: '20px', display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
          <div>
            <span style={{ fontSize: '11px', fontWeight: 600, color: '#64748b', textTransform: 'uppercase', letterSpacing: '0.05em' }}>Target Endpoint: </span>
            <code style={{ fontSize: '12px', fontWeight: 600, color: '#2563eb' }}>{endpointUrl}</code>
          </div>
          <span style={{ display: 'inline-flex', alignItems: 'center', gap: '6px', fontSize: '12px', color: '#16a34a', fontWeight: 600 }}>
            <span style={{ width: '8px', height: '8px', borderRadius: '50%', background: '#22c55e' }} />
            Active
          </span>
        </div>

        {/* Tab Selection */}
        <div style={{ display: 'flex', borderBottom: '1px solid #e2e8f0', marginBottom: '16px' }}>
          {[
            { id: 'python', label: 'Python (gradio_client)' },
            { id: 'js', label: 'JavaScript / Node' },
            { id: 'curl', label: 'cURL / REST' },
          ].map((tab) => (
            <button
              key={tab.id}
              onClick={() => setActiveTab(tab.id as any)}
              style={{
                padding: '8px 16px',
                border: 'none',
                background: 'none',
                cursor: 'pointer',
                fontWeight: activeTab === tab.id ? 700 : 500,
                fontSize: '13px',
                color: activeTab === tab.id ? '#4f46e5' : '#64748b',
                borderBottom: activeTab === tab.id ? '2px solid #4f46e5' : '2px solid transparent',
                marginBottom: '-1px',
              }}
            >
              {tab.label}
            </button>
          ))}
        </div>

        {/* Code Snippet Box */}
        <div style={{ position: 'relative', marginBottom: '24px' }}>
          <pre
            style={{
              background: '#0f172a',
              color: '#f8fafc',
              padding: '16px',
              borderRadius: '10px',
              fontSize: '12.5px',
              lineHeight: 1.55,
              overflowX: 'auto',
              fontFamily: 'ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace',
              margin: 0,
            }}
          >
            {getCurrentCode()}
          </pre>
          <button
            onClick={handleCopy}
            style={{
              position: 'absolute',
              top: '10px',
              right: '10px',
              padding: '6px 12px',
              background: copied ? '#16a34a' : 'rgba(255, 255, 255, 0.15)',
              border: 'none',
              borderRadius: '6px',
              color: '#ffffff',
              fontSize: '11.5px',
              fontWeight: 600,
              cursor: 'pointer',
              transition: 'background 0.2s',
            }}
          >
            {copied ? '✓ Copied!' : '📋 Copy Code'}
          </button>
        </div>

        {/* API Specification */}
        <div style={{ borderTop: '1px solid #e2e8f0', paddingTop: '16px' }}>
          <h4 style={{ fontSize: '13px', fontWeight: 700, margin: '0 0 10px', textTransform: 'uppercase', letterSpacing: '0.04em', color: '#475569' }}>
            Endpoint Parameters: <code style={{ color: '#4f46e5' }}>/translate_text</code>
          </h4>
          <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '10px', marginBottom: '16px' }}>
            <div style={{ background: '#f8fafc', padding: '10px 12px', borderRadius: '8px', border: '1px solid #f1f5f9' }}>
              <div style={{ fontSize: '12px', fontWeight: 700, color: '#1e293b' }}>input_text (str, required)</div>
              <div style={{ fontSize: '11px', color: '#64748b' }}>Devanagari text in Hindi or Garhwali</div>
            </div>
            <div style={{ background: '#f8fafc', padding: '10px 12px', borderRadius: '8px', border: '1px solid #f1f5f9' }}>
              <div style={{ fontSize: '12px', fontWeight: 700, color: '#1e293b' }}>direction (str, default: 'hi ➔ gbm')</div>
              <div style={{ fontSize: '11px', color: '#64748b' }}>'Hindi to Garhwali' or 'Garhwali to Hindi'</div>
            </div>
            <div style={{ background: '#f8fafc', padding: '10px 12px', borderRadius: '8px', border: '1px solid #f1f5f9' }}>
              <div style={{ fontSize: '12px', fontWeight: 700, color: '#1e293b' }}>num_beams (int, default: 4)</div>
              <div style={{ fontSize: '11px', color: '#64748b' }}>Beam search exploration width (1 to 8)</div>
            </div>
            <div style={{ background: '#f8fafc', padding: '10px 12px', borderRadius: '8px', border: '1px solid #f1f5f9' }}>
              <div style={{ fontSize: '12px', fontWeight: 700, color: '#1e293b' }}>repetition_penalty (float, default: 1.3)</div>
              <div style={{ fontSize: '11px', color: '#64748b' }}>Prevents cyclical repetitive outputs</div>
            </div>
          </div>

          <h4 style={{ fontSize: '13px', fontWeight: 700, margin: '0 0 10px', textTransform: 'uppercase', letterSpacing: '0.04em', color: '#475569' }}>
            Return Signature: <code style={{ color: '#4f46e5' }}>tuple[str, str, str]</code>
          </h4>
          <ul style={{ margin: 0, paddingLeft: '20px', fontSize: '12px', color: '#475569', lineHeight: 1.7 }}>
            <li><code>[0]</code>: <strong>Translation Output</strong> — The translated Devanagari sentence.</li>
            <li><code>[1]</code>: <strong>Inference Latency</strong> — Execution time in milliseconds.</li>
            <li><code>[2]</code>: <strong>Linguistic Quality Note</strong> — Diagnostic check for Hindi copula leakage.</li>
          </ul>
        </div>

        {/* Footer Actions */}
        <div style={{ marginTop: '24px', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
          <a
            href={endpointUrl}
            target="_blank"
            rel="noopener noreferrer"
            style={{ fontSize: '12px', color: '#4f46e5', fontWeight: 600, textDecoration: 'none' }}
          >
            Open Live Web UI in Browser ↗
          </a>
          <button
            onClick={onClose}
            style={{
              padding: '8px 18px',
              borderRadius: '8px',
              background: '#e2e8f0',
              border: 'none',
              fontWeight: 600,
              fontSize: '13px',
              color: '#334155',
              cursor: 'pointer',
            }}
          >
            Close
          </button>
        </div>
      </div>
    </div>
  );
};
