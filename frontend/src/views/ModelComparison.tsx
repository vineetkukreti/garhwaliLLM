import React, { useState } from 'react';
import { PageTitle } from '../components/common/PageTitle';
import { Section } from '../components/common/Section';
import { Button } from '../components/common/Button';
import { Badge } from '../components/common/Badge';

export const ModelComparison: React.FC = () => {
  const [prompt, setPrompt] = useState('मैं कल गाँव जा रहा हूँ।');

  const MODEL_OUTPUTS = [
    {
      model: 'Baseline v1 (Early Fine-tune)',
      version: 'v1.0-checkpoint',
      output: 'मैं कल गाँव जा रहा हूँ।',
      chrF: 42.1,
      leakage: 'Severe (100% Hindi leakage - no Garhwali morphology)',
      status: 'regressed',
      tone: 'red'
    },
    {
      model: 'V2 Closed-Template Model',
      version: 'v2.0-baseline',
      output: 'मि काल गौं मा जान्दा छौं।',
      chrF: 68.4,
      leakage: 'Partial (Aspect mismatch: Habitual -न्दा instead of Progressive -णु)',
      status: 'partial',
      tone: 'amber'
    },
    {
      model: 'V3 / V4 Unified Multi-Aspect (Active)',
      version: 'v3.0-best (mT5-small)',
      output: 'मि काल गौं जाणु छौं।',
      chrF: 94.2,
      leakage: 'Zero Leakage (Accurate 1sg progressive -णु छौं agreement)',
      status: 'optimal',
      tone: 'green'
    }
  ];

  return (
    <div className="model-comparison-view">
      <PageTitle
        eyebrow="MODEL TESTING & BENCHMARKING"
        title="Model Checkpoint Comparison"
        subtitle="Side-by-side evaluation of outputs across model iterations (V1 baseline vs V2 vs V3 candidate)."
      />

      <Section title="Test Sentence">
        <div className="comparison-input-box">
          <input
            className="comparison-input devanagari"
            value={prompt}
            onChange={(e) => setPrompt(e.target.value)}
            placeholder="Type a Hindi sentence to compare model outputs…"
          />
          <Button variant="primary">Compare Models <span>→</span></Button>
        </div>
      </Section>

      <div className="model-cards-grid">
        {MODEL_OUTPUTS.map((m) => (
          <div key={m.model} className="model-version-card">
            <div className="card-head">
              <div>
                <strong>{m.model}</strong>
                <span className="mono version-sub">{m.version}</span>
              </div>
              <Badge tone={m.tone as any}>{m.status.toUpperCase()}</Badge>
            </div>

            <div className="output-display">
              <span className="out-label">Generated Translation:</span>
              <p className="devanagari output-text">{m.output}</p>
            </div>

            <div className="card-metrics">
              <div className="metric-item">
                <span>Estimated chrF++:</span>
                <b>{m.chrF}</b>
              </div>
              <div className="metric-item">
                <span>Leakage Assessment:</span>
                <small>{m.leakage}</small>
              </div>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};
