import React, { useState } from 'react';
import { PageTitle } from '../components/common/PageTitle';
import { Section } from '../components/common/Section';
import { Button } from '../components/common/Button';
import { Badge } from '../components/common/Badge';

export const ImportWizard: React.FC = () => {
  const [step, setStep] = useState(1);
  const [selectedFile, setSelectedFile] = useState<File | null>(null);

  return (
    <div className="import-wizard-view">
      <PageTitle
        eyebrow="ADMIN & PIPELINE / IMPORT"
        title="Import Candidate Batch"
        subtitle="Ingest JSONL or CSV batches with automated schema validation and license gate checks."
      />

      <div className="wizard">
        <div className="wizard-steps">
          {['Upload File', 'Map Fields', 'Validate Schema', 'Commit to Staging'].map((x, i) => (
            <div className={step === i + 1 ? 'current' : step > i + 1 ? 'done' : ''} key={x}>
              <span>{step > i + 1 ? '✓' : i + 1}</span>
              {x}
            </div>
          ))}
        </div>

        {step === 1 && (
          <div className="wizard-body">
            <div className="dropzone">
              <div className="upload-icon">⇧</div>
              <h2>Drop a Candidate Dataset File Here</h2>
              <p>Supports JSONL, CSV or TSV · Up to 100 MB</p>
              <label className="button button-secondary" htmlFor="candidate-file">Choose File</label>
              <input
                id="candidate-file"
                type="file"
                accept=".jsonl,.csv,.tsv"
                hidden
                onChange={(event) => setSelectedFile(event.target.files?.[0] || null)}
              />
              <small>{selectedFile ? `Selected: ${selectedFile.name}` : 'No file selected · example: B-04.jsonl'}</small>
            </div>
          </div>
        )}

        {step === 2 && (
          <div className="wizard-body">
            <Section title="Map Incoming Column Fields">
              <div className="mapping-list">
                {[
                  ['hi_text', 'Hindi Source Sentence'],
                  ['gbm_text', 'Garhwali Candidate Output'],
                  ['source_id', 'Source Dataset ID'],
                  ['provenance_type', 'Provenance Category'],
                  ['quality_status', 'Review Status']
                ].map((x) => (
                  <div key={x[0]}>
                    <span className="mono">{x[0]}</span>
                    <span>→</span>
                    <select defaultValue={x[1]}>
                      <option>{x[1]}</option>
                      <option>Ignore field</option>
                    </select>
                    <Badge tone="green">Matched</Badge>
                  </div>
                ))}
              </div>
            </Section>
          </div>
        )}

        {step === 3 && (
          <div className="wizard-body">
            <div className="validation-result">
              <div className="validation-icon green-bg">✓</div>
              <h2>Schema Validation Passed</h2>
              <p>500 records · 0 malformed rows · 0 duplicate keys</p>
              <div className="validation-warnings">
                <span>!</span> 500 candidate pairs will be added as SILVER and require bilingual review.
              </div>
            </div>
          </div>
        )}

        {step === 4 && (
          <div className="wizard-body">
            <div className="validation-result">
              <div className="validation-icon green-bg">✓</div>
              <h2>Ready to Commit to Staging</h2>
              <p>Records will be added to the review queue with immutable provenance manifests.</p>
              <Button variant="primary">Commit to Review Queue</Button>
            </div>
          </div>
        )}

        <div className="wizard-footer">
          <Button variant="secondary" disabled={step === 1} onClick={() => setStep(step - 1)}>
            ← Back
          </Button>
          <span>Step {step} of 4</span>
          <Button disabled={step === 4 || (step === 1 && !selectedFile)} onClick={() => setStep(step + 1)}>
            {step === 3 ? 'Review Commit' : 'Continue'} <span>→</span>
          </Button>
        </div>
      </div>
    </div>
  );
};
