import React, { useState } from 'react';
import { PageTitle } from '../components/common/PageTitle';
import { Button } from '../components/common/Button';
import { Badge } from '../components/common/Badge';
import { Tag } from '../components/common/Tag';

export const BlindReview: React.FC = () => {
  const [decision, setDecision] = useState<'correct' | 'needs_correction' | 'reject'>('needs_correction');
  const [correctedText, setCorrectedText] = useState('उ घौर पर छौ।');
  const [remarks, setRemarks] = useState('');
  const [submitted, setSubmitted] = useState(false);

  return (
    <div className="blind-review-view">
      <PageTitle
        eyebrow="QUALITY CONTROL / SECOND REVIEW"
        title="Blind Second Review"
        subtitle="A fresh reviewer inspects the candidate without seeing the first reviewer's decision to avoid consensus bias."
        action={<Badge tone="violet">3 Assigned to you</Badge>}
      />

      <div className="blind-banner">
        <div className="blind-icon">◉</div>
        <div>
          <strong>Blind Review Mode Active</strong>
          <p>First-reviewer decisions, notes, and tags remain masked until you submit your independent judgment.</p>
        </div>
        <span className="lock">⌘ Protected</span>
      </div>

      <div className="blind-card">
        <div className="review-meta">
          <span>
            <Badge tone="blue">Hindi → Garhwali</Badge> <span className="mono">V3-B02-0088</span>
          </span>
          <span>Second Review · 01 of 03</span>
        </div>

        <div className="blind-pair">
          <div>
            <span className="language-label"><span className="language-dot hi" /> Hindi Source</span>
            <p className="devanagari">वह घर पर था।</p>
          </div>
          <div>
            <span className="language-label"><span className="language-dot gbm" /> Garhwali Candidate</span>
            <p className="devanagari">उ घौर पर छौ।</p>
          </div>
        </div>

        <div className="blind-form">
          <h3>Your Independent Decision</h3>
          <div className="choice-line">
            <button
              className={`outline-choice ${decision === 'correct' ? 'selected' : ''}`}
              onClick={() => setDecision('correct')}
            >
              ✓ Looks correct
            </button>
            <button
              className={`outline-choice ${decision === 'needs_correction' ? 'selected' : ''}`}
              onClick={() => setDecision('needs_correction')}
            >
              ✎ Needs correction
            </button>
            <button
              className={`outline-choice ${decision === 'reject' ? 'selected' : ''}`}
              onClick={() => setDecision('reject')}
            >
              × Reject
            </button>
          </div>

          <label className="field">
            <span>Your Corrected Translation:</span>
            <input
              className="devanagari"
              value={correctedText}
              onChange={(e) => setCorrectedText(e.target.value)}
            />
          </label>

          <div className="tag-cloud">
            <Tag name="MORPHOLOGY" color="blue" />
            <Tag name="GENDER_NUMBER" color="amber" />
          </div>

          <textarea
            className="remarks"
            placeholder="Explain your independent decision rationale…"
            value={remarks}
            onChange={(e) => setRemarks(e.target.value)}
          />
        </div>

        <div className="decision-footer">
          <span className="required-note">
            If your decision conflicts with Reviewer 1, this item will automatically route to Adjudication.
          </span>
          <Button
            variant="primary"
            onClick={() => setSubmitted(true)}
            disabled={submitted}
          >
            {submitted ? '✓ Second Review Submitted' : 'Submit Second Review'} <span>→</span>
          </Button>
        </div>
      </div>
    </div>
  );
};
