import React, { useState } from 'react';
import { PageTitle } from '../components/common/PageTitle';
import { Section } from '../components/common/Section';
import { Button } from '../components/common/Button';
import { Badge } from '../components/common/Badge';
import { Tag } from '../components/common/Tag';

export const AdjudicationDesk: React.FC = () => {
  const [adjudicatedText, setAdjudicatedText] = useState('उ घौर पर छौ।');
  const [rationale, setRationale] = useState(
    'Masculine singular subject agreed with छौ under the Chatak 1959 past copula paradigm (p. 145).'
  );
  const [finalChoice, setFinalChoice] = useState<'accept' | 'route' | 'reject'>('accept');
  const [decisionRecorded, setDecisionRecorded] = useState(false);

  return (
    <div className="adjudication-desk-view">
      <PageTitle
        eyebrow="QUALITY CONTROL / ADJUDICATION"
        title="Adjudication Desk"
        subtitle="Make the authoritative call on conflicts. Your decision is immutable and unlocks promotion to Gold."
        action={<Badge tone="red">2 Waiting for Decision</Badge>}
      />

      <div className="adjudication-layout">
        <Section title="Conflict Case Details">
          <div className="adjudication-id">
            <span className="mono">V3-B02-0088</span>
            <Badge tone="red">High Priority</Badge>
            <span>Opened 2 hours ago</span>
          </div>

          <div className="context-pair">
            <div>
              <span>HINDI SOURCE</span>
              <p className="devanagari">वह घर पर था।</p>
            </div>
            <div>
              <span>CONTEXT & GRAMMAR</span>
              <p>Past copula · Masculine singular agreement</p>
            </div>
          </div>

          <h3>Two Independent Reviewer Submissions</h3>

          <div className="decision-card">
            <div className="avatar avatar-coral">AS</div>
            <div>
              <strong>Anita Sharma (Reviewer 1)</strong>
              <small>Needs correction · 06 Sep, 15:12</small>
              <p className="devanagari">उ घौर पर छौ।</p>
              <Tag name="MORPHOLOGY" color="blue" />
            </div>
          </div>

          <div className="decision-card">
            <div className="avatar avatar-blue">RK</div>
            <div>
              <strong>Rakesh Kandari (Reviewer 2)</strong>
              <small>Needs correction · 06 Sep, 15:21</small>
              <p className="devanagari">उ घौर पर छी।</p>
              <Tag name="GENDER_NUMBER" color="amber" />
            </div>
          </div>
        </Section>

        <Section title="Authoritative Adjudication Resolution">
          <p className="muted">
            Reference standard: Dr. Govind Chatak (1959) confirms masculine singular past copula is{' '}
            <b className="devanagari">छौ</b>.
          </p>

          <label className="field">
            <span>Canonical Garhwali Gold Form:</span>
            <input
              className="devanagari"
              value={adjudicatedText}
              onChange={(e) => setAdjudicatedText(e.target.value)}
            />
          </label>

          <div className="tag-cloud">
            <Tag name="MORPHOLOGY" color="blue" />
            <Tag name="GENDER_NUMBER" color="amber" />
          </div>

          <label className="field">
            <span>Adjudicator Rationale & Citation <i>(Required for audit)</i></span>
            <textarea
              value={rationale}
              onChange={(e) => setRationale(e.target.value)}
              rows={3}
            />
          </label>

          <div className="final-choice">
            <button
              className={finalChoice === 'accept' ? 'selected' : ''}
              onClick={() => setFinalChoice('accept')}
            >
              ✓ Accept canonical form into Gold
            </button>
            <button
              className={finalChoice === 'route' ? 'selected' : ''}
              onClick={() => setFinalChoice('route')}
            >
              ↺ Route to native field elicitation
            </button>
            <button
              className={finalChoice === 'reject' ? 'selected' : ''}
              onClick={() => setFinalChoice('reject')}
            >
              × Reject candidate completely
            </button>
          </div>

          <Button
            variant="primary"
            onClick={() => setDecisionRecorded(true)}
            disabled={decisionRecorded}
          >
            {decisionRecorded ? '✓ Adjudication Committed' : 'Record Immutable Gold Decision →'}
          </Button>

          <small className="immutable">
            🔒 This action creates an immutable SHA-256 event with your reviewer signature.
          </small>
        </Section>
      </div>
    </div>
  );
};
