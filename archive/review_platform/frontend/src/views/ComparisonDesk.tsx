import React from 'react';
import { PageTitle } from '../components/common/PageTitle';
import { Button } from '../components/common/Button';
import { Badge } from '../components/common/Badge';
import { Tag } from '../components/common/Tag';

export const ComparisonDesk: React.FC<{ onOpenAdjudication?: () => void }> = ({ onOpenAdjudication }) => {
  const conflicts = [
    {
      id: 'V3-B02-0088',
      reviewerA: { name: 'Anita Sharma', text: 'उ घौर पर छौ।', tag: 'MORPHOLOGY', color: 'blue' },
      reviewerB: { name: 'Rakesh Kandari', text: 'उ घौर पर छी।', tag: 'GENDER_NUMBER', color: 'amber' },
      context: 'Past copula · Masculine singular agreement mismatch'
    },
    {
      id: 'MORPH-ASPECT-05',
      reviewerA: { name: 'Rakesh Kandari', text: '-दि (Short i)', tag: 'ORTHOGRAPHY', color: 'blue' },
      reviewerB: { name: 'Priya Mehta', text: '-दी (Long ee)', tag: 'DIALECT_VARIANT', color: 'teal' },
      context: 'Habitual feminine singular suffix diacritics'
    }
  ];

  return (
    <div className="comparison-desk-view">
      <PageTitle
        eyebrow="QUALITY CONTROL / COMPARISON"
        title="Compare Independent Decisions"
        subtitle="Reviewer divergences are made transparent for adjudicators to review canonical citations."
        action={<Button variant="secondary">Export Conflict Report ↓</Button>}
      />

      <div className="compare-list">
        {conflicts.map((item) => (
          <article className="compare-card" key={item.id}>
            <div className="compare-head">
              <span className="mono">{item.id}</span>
              <Badge tone="red">Conflict Detected</Badge>
              <span>2 Reviewers · {item.context}</span>
            </div>

            <div className="compare-answers">
              <div>
                <div className="answer-label">
                  REVIEWER A <span>{item.reviewerA.name}</span>
                </div>
                <p className="devanagari">{item.reviewerA.text}</p>
                <Tag name={item.reviewerA.tag} color={item.reviewerA.color} />
              </div>

              <div className="versus">VS</div>

              <div>
                <div className="answer-label">
                  REVIEWER B <span>{item.reviewerB.name}</span>
                </div>
                <p className="devanagari">{item.reviewerB.text}</p>
                <Tag name={item.reviewerB.tag} color={item.reviewerB.color} />
              </div>
            </div>

            <div className="compare-footer">
              <span>Requires Adjudication Desk resolution</span>
              <Button variant="secondary" onClick={onOpenAdjudication}>
                Open Adjudication Desk →
              </Button>
            </div>
          </article>
        ))}
      </div>
    </div>
  );
};
