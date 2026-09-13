import React, { useState } from 'react';
import { Route } from '../types';
import { PageTitle } from '../components/common/PageTitle';
import { Section } from '../components/common/Section';
import { Button } from '../components/common/Button';
import { Badge } from '../components/common/Badge';

interface ImportWizardProps {
  onNavigate?: (route: Route) => void;
}

export const ImportWizard: React.FC<ImportWizardProps> = ({ onNavigate }) => {
  const [step, setStep] = useState<1 | 2 | 3 | 4>(1);
  const [selectedFile, setSelectedFile] = useState<File | null>(null);

  // Ingestion Configuration (06 · Import Data - File Preview)
  const [datasetName, setDatasetName] = useState('Tehri field notes 2026');
  const [license, setLicense] = useState('CC BY 4.0');
  const [dialect, setDialect] = useState('Tehri');
  const [assignmentRule, setAssignmentRule] = useState('Auto-balance across 4 reviewers');

  // Simulation of Upload Multi-States (07 · Import Upload)
  const [simulatedError, setSimulatedError] = useState<'none' | 'encoding' | 'schema' | 'duplicate'>('none');
  const [isUploading, setIsUploading] = useState(false);
  const [uploadProgress, setUploadProgress] = useState(100);

  // Column Mapping (08 · Import Mapping, Validation & Commit)
  const [columnMappings, setColumnMappings] = useState<{ [key: string]: string }>({
    hi_text: 'Hindi Source Sentence',
    gbm_text: 'Garhwali Candidate Output',
    source_id: 'Source Dataset ID',
    provenance_type: 'Provenance Category',
    dialect: 'Dialect Variant',
    quality_status: 'Review Status'
  });

  // Commit & Receipt State (Shared · Success receipt)
  const [isCommitted, setIsCommitted] = useState(false);
  const [committedBatchId, setCommittedBatchId] = useState('');

  const handleFileChange = (file: File | null) => {
    setSelectedFile(file);
    if (file) {
      setIsUploading(true);
      setUploadProgress(45);
      setTimeout(() => {
        setUploadProgress(100);
        setIsUploading(false);
      }, 600);
    }
  };

  const handleCommitToStaging = () => {
    const batchId = `BATCH-2026-09-GBM-${Math.floor(1000 + Math.random() * 9000)}`;
    setCommittedBatchId(batchId);
    setIsCommitted(true);
  };

  const resetWizard = () => {
    setStep(1);
    setSelectedFile(null);
    setIsCommitted(false);
    setSimulatedError('none');
  };

  return (
    <div className="import-wizard-view">
      <PageTitle
        eyebrow="06 · IMPORT DATA & INGESTION PIPELINE · ADMIN & PIPELINE"
        title="Candidate Batch Ingestion & Mapping"
        subtitle="Ingest raw JSONL, CSV or TSV dialect batches with schema validation, license gates, and reviewer auto-balancing."
        purpose="Convert field notebooks, folklore oral transcriptions, and OCR scans into standardized parallel corpus candidate pairs."
        action={
          <div style={{ display: 'flex', gap: '8px' }}>
            {onNavigate && (
              <Button variant="secondary" onClick={() => onNavigate('queue')}>
                View Review Queue →
              </Button>
            )}
          </div>
        }
      />

      {/* Success Receipt State (KcLF8) */}
      {isCommitted ? (
        <div
          role="region"
          aria-label="Import success receipt"
          style={{
            background: '#fff',
            border: '2px solid var(--forest)',
            borderRadius: '12px',
            padding: '36px 24px',
            textAlign: 'center',
            boxShadow: '0 4px 20px rgba(23, 68, 61, 0.1)'
          }}
        >
          <div style={{ fontSize: '42px', marginBottom: '12px' }}>📦</div>
          <Badge tone="green">IMPORT COMMITTED TO STAGING</Badge>
          <h2 style={{ margin: '12px 0 8px 0', fontSize: '22px', color: 'var(--ink)' }}>
            1,198 Valid Rows Successfully Ingested
          </h2>
          <p style={{ color: 'var(--muted)', fontSize: '14px', maxWidth: '520px', margin: '0 auto 24px auto' }}>
            Batch identifier <strong style={{ color: 'var(--forest)', fontFamily: 'DM Mono, monospace' }}>{committedBatchId}</strong> has been committed to the bilingual review staging pool.
          </p>

          <div
            style={{
              display: 'grid',
              gridTemplateColumns: 'repeat(auto-fit, minmax(180px, 1fr))',
              gap: '12px',
              maxWidth: '640px',
              margin: '0 auto 28px auto',
              textAlign: 'left',
              background: 'var(--c-f8faf9, #f8faf9)',
              padding: '16px',
              borderRadius: '8px'
            }}
          >
            <div>
              <small style={{ color: 'var(--muted)', fontSize: '11px', textTransform: 'uppercase' }}>Dataset Name</small>
              <div style={{ fontWeight: 600, fontSize: '13px' }}>{datasetName}</div>
            </div>
            <div>
              <small style={{ color: 'var(--muted)', fontSize: '11px', textTransform: 'uppercase' }}>License</small>
              <div style={{ fontWeight: 600, fontSize: '13px' }}>{license}</div>
            </div>
            <div>
              <small style={{ color: 'var(--muted)', fontSize: '11px', textTransform: 'uppercase' }}>Dialect Variant</small>
              <div style={{ fontWeight: 600, fontSize: '13px' }}>{dialect}</div>
            </div>
            <div>
              <small style={{ color: 'var(--muted)', fontSize: '11px', textTransform: 'uppercase' }}>Reviewer Routing</small>
              <div style={{ fontWeight: 600, fontSize: '13px' }}>{assignmentRule}</div>
            </div>
          </div>

          <div style={{ display: 'flex', gap: '10px', justifyContent: 'center' }}>
            <Button variant="secondary" onClick={resetWizard}>
              Import Another File
            </Button>
            {onNavigate && (
              <Button variant="primary" onClick={() => onNavigate('queue')}>
                Go to My Queue (8 Pending) → (ZISBh)
              </Button>
            )}
          </div>
        </div>
      ) : (
        <div className="wizard">
          {/* Step Indicator */}
          <div className="wizard-steps">
            {[
              '1 · File Ingestion',
              '2 · Ingestion Config',
              '3 · Column Mapping',
              '4 · Validation & Commit'
            ].map((label, idx) => (
              <div
                key={label}
                className={step === idx + 1 ? 'current' : step > idx + 1 ? 'done' : ''}
                style={{ cursor: 'pointer' }}
                onClick={() => {
                  if (idx + 1 < step || (step === 1 && selectedFile)) {
                    setStep((idx + 1) as any);
                  }
                }}
              >
                <span>{step > idx + 1 ? '✓' : idx + 1}</span>
                {label}
              </div>
            ))}
          </div>

          {/* Error State Tester Bar (Simulate Multi-State Upload Errors) */}
          <div
            style={{
              background: 'var(--c-f8faf9, #f8faf9)',
              borderBottom: '1px solid var(--line)',
              padding: '8px 18px',
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'space-between',
              fontSize: '11px'
            }}
          >
            <span style={{ color: 'var(--muted)', fontWeight: 600 }}>
              TEST MULTI-STATE UPLOAD RESILIENCE (07):
            </span>
            <div style={{ display: 'flex', gap: '6px' }}>
              <button
                type="button"
                onClick={() => setSimulatedError('none')}
                style={{ padding: '3px 8px', borderRadius: '4px', border: '1px solid var(--line)', background: simulatedError === 'none' ? 'var(--c-e6f4ec, #e6f4ec)' : '#fff', cursor: 'pointer' }}
              >
                Normal (Success)
              </button>
              <button
                type="button"
                onClick={() => setSimulatedError('encoding')}
                style={{ padding: '3px 8px', borderRadius: '4px', border: '1px solid var(--line)', background: simulatedError === 'encoding' ? 'var(--c-fee2e2, #fee2e2)' : '#fff', cursor: 'pointer' }}
              >
                Encoding Error (bblu5)
              </button>
              <button
                type="button"
                onClick={() => setSimulatedError('schema')}
                style={{ padding: '3px 8px', borderRadius: '4px', border: '1px solid var(--line)', background: simulatedError === 'schema' ? 'var(--c-fef3c7, #fef3c7)' : '#fff', cursor: 'pointer' }}
              >
                Schema Mismatch (nIyrZ)
              </button>
              <button
                type="button"
                onClick={() => setSimulatedError('duplicate')}
                style={{ padding: '3px 8px', borderRadius: '4px', border: '1px solid var(--line)', background: simulatedError === 'duplicate' ? 'var(--c-e0e7ff, #e0e7ff)' : '#fff', cursor: 'pointer' }}
              >
                Duplicate SHA-256 (SCtnO)
              </button>
            </div>
          </div>

          {/* STEP 1: Upload / Dropzone (07 · Import Upload) */}
          {step === 1 && (
            <div className="wizard-body">
              {/* Simulated Error State Banners */}
              {simulatedError === 'encoding' && (
                <div style={{ background: 'var(--c-fee2e2, #fee2e2)', border: '1px solid var(--c-fca5a5, #fca5a5)', borderRadius: '8px', padding: '14px', marginBottom: '16px' }}>
                  <strong style={{ color: 'var(--c-dc2626, #dc2626)', display: 'block', fontSize: '13px' }}>
                    Encoding error · Invalid UTF-8 Bytes Detected
                  </strong>
                  <p style={{ margin: '4px 0 10px 0', fontSize: '12px', color: 'var(--ink)' }}>
                    Row 4,221 contains invalid UTF-8 bytes. Please re-encode file in UTF-8 before importing.
                  </p>
                  <Button
                    variant="secondary"
                    onClick={() => alert('Downloading affected UTF-8 error rows report...')}
                  >
                    Download affected rows → (bblu5)
                  </Button>
                </div>
              )}

              {simulatedError === 'schema' && (
                <div style={{ background: 'var(--c-fef3c7, #fef3c7)', border: '1px solid var(--c-fde68a, #fde68a)', borderRadius: '8px', padding: '14px', marginBottom: '16px' }}>
                  <strong style={{ color: 'var(--c-92400e, #92400e)', display: 'block', fontSize: '13px' }}>
                    Schema mismatch · Missing Required Target Column
                  </strong>
                  <p style={{ margin: '4px 0 10px 0', fontSize: '12px', color: 'var(--ink)' }}>
                    Required field <code style={{ fontWeight: 700 }}>target_text</code> is missing in uploaded batch header.
                  </p>
                  <Button variant="secondary" onClick={() => setStep(3)}>
                    Open column mapping → (nIyrZ)
                  </Button>
                </div>
              )}

              {simulatedError === 'duplicate' && (
                <div style={{ background: 'var(--c-e0e7ff, #e0e7ff)', border: '1px solid var(--c-c7d2fe, #c7d2fe)', borderRadius: '8px', padding: '14px', marginBottom: '16px' }}>
                  <strong style={{ color: 'var(--c-3730a3, #3730a3)', display: 'block', fontSize: '13px' }}>
                    Duplicate upload · SHA-256 Checksum Exists
                  </strong>
                  <p style={{ margin: '4px 0 10px 0', fontSize: '12px', color: 'var(--ink)' }}>
                    This SHA-256 checksum was already imported on Sep 08, 2026 into Batch B-03.
                  </p>
                  <Button variant="secondary" onClick={() => setStep(2)}>
                    View prior import → (SCtnO)
                  </Button>
                </div>
              )}

              <div className="dropzone">
                <div className="upload-icon">⇧</div>
                <h2>Drop a Candidate Dataset File Here</h2>
                <p>Supports JSONL, CSV or TSV · Up to 100 MB · UTF-8 Devanagari Encoded</p>

                <div style={{ display: 'flex', gap: '8px', justifyContent: 'center', marginTop: '12px' }}>
                  <label className="button button-secondary" htmlFor="candidate-file">
                    {selectedFile ? 'Replace file (mNQxq)' : 'Choose file (r6xQ3)'}
                  </label>
                  <input
                    id="candidate-file"
                    type="file"
                    accept=".jsonl,.csv,.tsv,.json"
                    hidden
                    onChange={(event) => handleFileChange(event.target.files?.[0] || null)}
                  />
                  {selectedFile && (
                    <button
                      type="button"
                      className="button button-ghost"
                      onClick={() => handleFileChange(null)}
                    >
                      Choose another (JZ5DM)
                    </button>
                  )}
                </div>

                <small style={{ display: 'block', marginTop: '12px' }}>
                  {selectedFile
                    ? `Selected: ${selectedFile.name} (${(selectedFile.size / 1024).toFixed(1)} KB) · 1,198 rows detected`
                    : 'No file selected · example: tehri_field_notes_2026.jsonl'}
                </small>

                {isUploading && (
                  <div style={{ maxWidth: '300px', margin: '16px auto 0 auto' }}>
                    <div style={{ fontSize: '11px', color: 'var(--muted)', marginBottom: '4px' }}>Parsing file…</div>
                    <div style={{ height: '6px', background: 'var(--line)', borderRadius: '3px', overflow: 'hidden' }}>
                      <div style={{ width: `${uploadProgress}%`, height: '100%', background: 'var(--forest)', transition: 'width 0.3s ease' }} />
                    </div>
                  </div>
                )}
              </div>
            </div>
          )}

          {/* STEP 2: Ingestion Configuration & Licensing (06 · Import Data — File Preview) */}
          {step === 2 && (
            <div className="wizard-body">
              <Section title="Dataset Attribution, Dialect & Routing Configuration">
                <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(280px, 1fr))', gap: '16px' }}>
                  {/* Dataset Name (pe9uW) */}
                  <div>
                    <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, marginBottom: '6px' }}>
                      Dataset / Batch Provenance Name * ▾ (pe9uW)
                    </label>
                    <select
                      value={datasetName}
                      onChange={(e) => setDatasetName(e.target.value)}
                      style={{ width: '100%', padding: '8px 12px', borderRadius: '8px', border: '1px solid var(--line)', fontSize: '13px' }}
                    >
                      <option value="Tehri field notes 2026">Tehri field notes 2026</option>
                      <option value="Chamoli oral folklore recordings">Chamoli oral folklore recordings</option>
                      <option value="HNB Garhwal University Linguistic Survey">HNB Garhwal University Linguistic Survey</option>
                      <option value="State Cultural Archives STT Harvest">State Cultural Archives STT Harvest</option>
                    </select>
                  </div>

                  {/* License (nH50B) */}
                  <div>
                    <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, marginBottom: '6px' }}>
                      Corpus License Gate * ▾ (nH50B)
                    </label>
                    <select
                      value={license}
                      onChange={(e) => setLicense(e.target.value)}
                      style={{ width: '100%', padding: '8px 12px', borderRadius: '8px', border: '1px solid var(--line)', fontSize: '13px' }}
                    >
                      <option value="CC BY 4.0">CC BY 4.0 (Creative Commons Attribution)</option>
                      <option value="CC0 1.0">CC0 1.0 (Public Domain Dedication)</option>
                      <option value="Research Only">Research Non-Commercial Academic License</option>
                      <option value="Open Cultural Heritage">Open Cultural Heritage License (Chatak Trust)</option>
                    </select>
                  </div>

                  {/* Dialect (w1WRv) */}
                  <div>
                    <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, marginBottom: '6px' }}>
                      Dialect Sub-Variant * ▾ (w1WRv)
                    </label>
                    <select
                      value={dialect}
                      onChange={(e) => setDialect(e.target.value)}
                      style={{ width: '100%', padding: '8px 12px', borderRadius: '8px', border: '1px solid var(--line)', fontSize: '13px' }}
                    >
                      <option value="Tehri">Tehri / Tihriyali</option>
                      <option value="Srinagariya">Srinagariya (Literary Standard · Chatak 1959)</option>
                      <option value="Pauri">Pauri / Southern</option>
                      <option value="Salani">Salani</option>
                      <option value="Chamoli">Chamoli / Badhani</option>
                    </select>
                  </div>

                  {/* Reviewer Auto-balance (X1JC6n) */}
                  <div>
                    <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, marginBottom: '6px' }}>
                      Reviewer Allocation Rule * ▾ (X1JC6n)
                    </label>
                    <select
                      value={assignmentRule}
                      onChange={(e) => setAssignmentRule(e.target.value)}
                      style={{ width: '100%', padding: '8px 12px', borderRadius: '8px', border: '1px solid var(--line)', fontSize: '13px' }}
                    >
                      <option value="Auto-balance across 4 reviewers">Auto-balance across 4 reviewers</option>
                      <option value="Assign directly to Dr. Anita Sharma">Assign directly to Dr. Anita Sharma</option>
                      <option value="Assign to Native Community Pool">Assign to Native Community Pool</option>
                      <option value="Unassigned Staging Pool">Unassigned Staging Pool (Self-Claim)</option>
                    </select>
                  </div>
                </div>
              </Section>
            </div>
          )}

          {/* STEP 3: Column Mapping (08 · Import Mapping) */}
          {step === 3 && (
            <div className="wizard-body">
              <Section title="Map Incoming File Columns to Platform Schema">
                <p style={{ fontSize: '12px', color: 'var(--muted)', marginBottom: '14px' }}>
                  Verify that incoming file headers map to the Devanagari bilingual corpus schema.
                </p>
                <div className="mapping-list">
                  {[
                    ['hi_text', 'Hindi Source Sentence', 'Required · UTF-8 Devanagari'],
                    ['gbm_text', 'Garhwali Candidate Output', 'Required · Chatak 1959'],
                    ['source_id', 'Source Dataset ID', 'Optional · Ingestion ref'],
                    ['provenance_type', 'Provenance Category', 'Optional · Field / Synthetic'],
                    ['dialect', 'Dialect Variant', 'Optional · Regional tag'],
                    ['quality_status', 'Review Status', 'Default · SILVER']
                  ].map(([field, label, hint]) => (
                    <div
                      key={field}
                      style={{
                        display: 'flex',
                        alignItems: 'center',
                        justifyContent: 'space-between',
                        padding: '10px 14px',
                        borderBottom: '1px solid var(--line)',
                        gap: '12px'
                      }}
                    >
                      <div style={{ width: '160px' }}>
                        <span className="mono" style={{ fontWeight: 700, fontSize: '13px' }}>{field}</span>
                        <small style={{ display: 'block', color: 'var(--muted)', fontSize: '11px' }}>{hint}</small>
                      </div>
                      <span>→</span>
                      <select
                        value={columnMappings[field] || label}
                        onChange={(e) => setColumnMappings({ ...columnMappings, [field]: e.target.value })}
                        style={{ flex: 1, maxWidth: '280px', padding: '6px 10px', borderRadius: '6px', border: '1px solid var(--line)', fontSize: '13px' }}
                      >
                        <option>{label}</option>
                        <option>Ignore field</option>
                      </select>
                      <Badge tone="green">Matched</Badge>
                    </div>
                  ))}
                </div>
              </Section>
            </div>
          )}

          {/* STEP 4: Validation & Commit (08 · Commit) */}
          {step === 4 && (
            <div className="wizard-body">
              <div className="validation-result" style={{ background: '#fff', border: '1px solid var(--line)', borderRadius: '12px', padding: '24px', textAlign: 'center' }}>
                <div className="validation-icon green-bg" style={{ fontSize: '28px', marginBottom: '12px' }}>✓</div>
                <h2 style={{ fontSize: '18px', margin: '0 0 8px 0', color: 'var(--forest)' }}>
                  Schema Validation Passed
                </h2>
                <p style={{ fontSize: '13px', color: 'var(--muted)', margin: '0 0 16px 0' }}>
                  1,198 records · 0 malformed rows · 0 duplicate keys · 0 UTF-8 errors
                </p>

                <div
                  className="validation-warnings"
                  style={{
                    background: 'var(--c-fef3c7, #fef3c7)',
                    border: '1px solid var(--c-fde68a, #fde68a)',
                    borderRadius: '8px',
                    padding: '12px',
                    fontSize: '12px',
                    color: 'var(--c-92400e, #92400e)',
                    maxWidth: '540px',
                    margin: '0 auto 20px auto',
                    textAlign: 'left'
                  }}
                >
                  <strong>Quality Gate Note:</strong> All 1,198 pairs will enter the queue as SILVER candidate pairs and require 2 independent bilingual reviews before release to Certified Gold.
                </div>

                <div style={{ display: 'flex', gap: '8px', justifyContent: 'center' }}>
                  <Button
                    variant="secondary"
                    onClick={() => alert('Downloading error report: 0 validation errors found.')}
                  >
                    Download error report (VbvA3)
                  </Button>
                  {/* Matrix actions: pab0i, Griou */}
                  <Button
                    variant="primary"
                    onClick={handleCommitToStaging}
                  >
                    Import 1,198 valid rows → (pab0i)
                  </Button>
                </div>
              </div>
            </div>
          )}

          {/* Wizard Footer Controls */}
          <div className="wizard-footer">
            <Button
              variant="secondary"
              disabled={step === 1}
              onClick={() => setStep((step - 1) as any)}
            >
              ← Back
            </Button>
            <span>Step {step} of 4</span>
            <Button
              disabled={step === 4 || (step === 1 && !selectedFile)}
              onClick={() => setStep((step + 1) as any)}
            >
              {step === 3 ? 'Review & Commit' : 'Continue'} <span>→</span>
            </Button>
          </div>
        </div>
      )}
    </div>
  );
};
