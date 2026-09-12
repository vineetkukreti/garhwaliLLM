import React from 'react';
import { PageTitle } from '../components/common/PageTitle';
import { Section } from '../components/common/Section';
import { Button } from '../components/common/Button';
import { Badge } from '../components/common/Badge';
import { Progress } from '../components/common/Progress';
import { GRAMMAR_RULES_DATA } from '../data/grammarRules';

export const GrammarStudio: React.FC = () => {
  return (
    <div className="grammar-studio-view">
      <PageTitle
        eyebrow="LINGUISTIC DATA / GRAMMAR"
        title="Grammar Guardrail Rules"
        subtitle="Verify machine-checkable regex guardrails, contrastive patterns, and textbook citations."
        action={<Button variant="secondary">Export Grammar Sheet ↓</Button>}
      />

      <div className="rule-grid">
        {GRAMMAR_RULES_DATA.map((rule) => (
          <article className="rule-card" key={rule.id}>
            <div className="rule-card-top">
              <Badge tone={rule.severity === 'hard' ? 'red' : 'amber'}>
                {rule.severity} rule
              </Badge>
              <span className="mono">{rule.id}</span>
            </div>

            <h2>{rule.title}</h2>
            <p>{rule.note}</p>

            <div className="rule-stat">
              <span>Confidence <b>{rule.confidence}%</b></span>
              <Progress value={rule.confidence} tone="green" />
            </div>

            <div className="rule-meta">
              <span>{rule.category}</span>
              <span>{rule.bilingual_examples.length} examples</span>
              <Badge tone={rule.status === 'curated' ? 'green' : 'amber'}>
                {rule.status}
              </Badge>
            </div>

            {rule.bilingual_examples.length > 0 && (
              <div className="rule-example">
                <span>GBM</span>
                <b className="devanagari">{rule.bilingual_examples[0].gbm}</b>
                <span>HI</span>
                <b className="devanagari">{rule.bilingual_examples[0].hi}</b>
              </div>
            )}

            <div className="card-action">
              <button className="text-button">View Regex Specification ↗</button>
              <Button variant="secondary">Test Rule</Button>
            </div>
          </article>
        ))}
      </div>
    </div>
  );
};
