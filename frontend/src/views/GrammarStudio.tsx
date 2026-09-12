import React, { useState, useEffect } from 'react';
import { PageTitle } from '../components/common/PageTitle';
import { Section } from '../components/common/Section';
import { Button } from '../components/common/Button';
import { Badge } from '../components/common/Badge';
import { Progress } from '../components/common/Progress';
import { GRAMMAR_RULES_DATA } from '../data/grammarRules';
import { fetchGrammarRules } from '../services/api';

export const GrammarStudio: React.FC = () => {
  const [rules, setRules] = useState<any[]>(GRAMMAR_RULES_DATA);

  useEffect(() => {
    fetchGrammarRules().then((res) => {
      if (res && res.length > 0) {
        const mapped = res.map((r: any) => ({
          id: r.rule_id || r.id,
          title: r.title || r.rule_id,
          note: r.usage_context || r.description || r.note || '',
          severity: r.severity || 'hard',
          confidence: Math.round((r.confidence || 0.95) * 100),
          category: r.category || 'morphosyntax',
          bilingual_examples: r.examples || r.bilingual_examples || [],
          status: r.status || 'curated',
          citation: r.source_document || r.citation || 'Central Garhwali Reference'
        }));
        setRules(mapped);
      }
    });
  }, []);
  return (
    <div className="grammar-studio-view">
      <PageTitle
        eyebrow="LINGUISTIC DATA / GRAMMAR"
        title="Grammar Guardrail Rules"
        subtitle="Verify machine-checkable regex guardrails, contrastive patterns, and textbook citations."
        action={<Button variant="secondary">Export Grammar Sheet ↓</Button>}
      />

      <div className="rule-grid">
        {rules.map((rule) => (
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
