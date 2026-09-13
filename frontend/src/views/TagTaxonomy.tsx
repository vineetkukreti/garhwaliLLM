import React, { useState, useEffect } from 'react';
import { PageTitle } from '../components/common/PageTitle';
import { Section } from '../components/common/Section';
import { Button } from '../components/common/Button';
import { Badge } from '../components/common/Badge';
import { Tag } from '../components/common/Tag';
import { fetchTags } from '../services/api';

interface TaxonomyTag {
  name: string;
  color: 'blue' | 'red' | 'amber' | 'green' | 'violet' | 'teal';
  count: number;
  desc: string;
  ruleRef: string;
  severity: 'hard' | 'medium' | 'soft';
}

const CANONICAL_TAGS: TaxonomyTag[] = [
  {
    name: 'HINDI_LEAKAGE',
    color: 'red',
    count: 142,
    desc: 'Uninflected Hindi verb, copula (है/हो/था), or lexical token present in Garhwali target.',
    ruleRef: 'Chatak (1959) §4.1',
    severity: 'hard'
  },
  {
    name: 'MORPHOLOGY_DISCORD',
    color: 'amber',
    count: 89,
    desc: 'Subject-verb agreement failure in gender, number, or aspectual suffixes (-णु vs -न्दा).',
    ruleRef: 'Chatak (1959) §3.2',
    severity: 'hard'
  },
  {
    name: 'ERGATIVE_ALIGNMENT',
    color: 'violet',
    count: 64,
    desc: 'Improper or missing -न marker in transitive past tense constructions (ve vs wen).',
    ruleRef: 'Chatak (1959) §2.4',
    severity: 'hard'
  },
  {
    name: 'POSTPOSITION_MISMATCH',
    color: 'blue',
    count: 51,
    desc: 'Incorrect case marker substitution (e.g. using Hindi को instead of Garhwali तैं / कु).',
    ruleRef: 'Chatak (1959) §3.1',
    severity: 'medium'
  },
  {
    name: 'ORTHOGRAPHY_RETROFLEX',
    color: 'teal',
    count: 38,
    desc: 'Missing Devanagari retroflex ळ (U+0933) in intervocalic native vocabulary.',
    ruleRef: 'Chatak (1959) §1.4',
    severity: 'medium'
  },
  {
    name: 'DIALECT_VARIANT',
    color: 'green',
    count: 27,
    desc: 'Valid Garhwali vernacular from alternate valley (Tehri / Salani / Badhani) mismatched to Srinagariya standard.',
    ruleRef: 'Dialect Atlas §5',
    severity: 'soft'
  }
];

export const TagTaxonomy: React.FC = () => {
  const [tags, setTags] = useState<TaxonomyTag[]>(CANONICAL_TAGS);
  const [showAddModal, setShowAddModal] = useState(false);
  const [newTagName, setNewTagName] = useState('');
  const [newTagDesc, setNewTagDesc] = useState('');
  const [newTagSeverity, setNewTagSeverity] = useState<'hard' | 'medium' | 'soft'>('medium');
  const [newTagRule, setNewTagRule] = useState('');
  const [toast, setToast] = useState<string | null>(null);

  useEffect(() => {
    fetchTags().then((data) => {
      if (data && data.length > 0) {
        // Enriched if DB active
      }
    });
  }, []);

  const handleCreateTag = () => {
    if (!newTagName.trim()) return;
    const colors: TaxonomyTag['color'][] = ['blue', 'teal', 'violet', 'amber'];
    const created: TaxonomyTag = {
      name: newTagName.trim().toUpperCase().replace(/\s+/g, '_'),
      color: colors[tags.length % colors.length],
      count: 0,
      desc: newTagDesc.trim() || 'Custom reviewer taxonomy tag',
      ruleRef: newTagRule.trim() || 'Empirical review annotation',
      severity: newTagSeverity
    };

    setTags([...tags, created]);
    setShowAddModal(false);
    setNewTagName('');
    setNewTagDesc('');
    setNewTagRule('');
    setToast(`✓ Created tag ${created.name}`);
    setTimeout(() => setToast(null), 3000);
  };

  return (
    <div className="tag-taxonomy-view">
      {/* Toast Feedback */}
      {toast && (
        <div style={{ padding: '10px 16px', background: 'var(--forest)', color: '#fff', borderRadius: '8px', marginBottom: '16px', fontSize: '13px', fontWeight: 600 }}>
          {toast}
        </div>
      )}

      {/* Header */}
      <PageTitle
        eyebrow="ADMIN & LINGUISTIC RIGOR / TAXONOMY"
        title="Error-Tag Taxonomy & Guardrails"
        subtitle="A shared linguistic taxonomy turns human corrections into structured quality signals for model fine-tuning."
        action={
          <Button variant="primary" onClick={() => setShowAddModal(true)}>
            Add Tag +
          </Button>
        }
      />

      {/* Taxonomy Cards Grid */}
      <div className="taxonomy-grid" style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(300px, 1fr))', gap: '20px', marginBottom: '28px' }}>
        {tags.map((tag) => (
          <article
            className="taxonomy-card"
            key={tag.name}
            style={{
              background: 'var(--panel)',
              border: '1px solid var(--line)',
              borderRadius: '12px',
              padding: '20px',
              boxShadow: 'var(--shadow)',
              display: 'flex',
              flexDirection: 'column',
              justifyContent: 'space-between',
              gap: '12px'
            }}
          >
            <div>
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '10px' }}>
                <Tag name={tag.name} color={tag.color} />
                <Badge tone={tag.severity === 'hard' ? 'red' : tag.severity === 'medium' ? 'amber' : 'green'}>
                  {tag.severity.toUpperCase()} GATE
                </Badge>
              </div>
              <p style={{ fontSize: '13px', color: 'var(--ink)', lineHeight: 1.5, margin: '0 0 10px' }}>
                {tag.desc}
              </p>
            </div>

            <div style={{ paddingTop: '10px', borderTop: '1px solid var(--line)', display: 'flex', justifyContent: 'space-between', alignItems: 'center', fontSize: '12px', color: 'var(--muted)' }}>
              <span>Rule: <strong>{tag.ruleRef}</strong></span>
              <strong style={{ color: 'var(--forest)' }}>{tag.count} occurrences</strong>
            </div>
          </article>
        ))}
      </div>

      {/* Tagging Guidelines Section */}
      <Section title="Tagging Guidelines for Linguistic Reviewers">
        <div className="guidance" style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(260px, 1fr))', gap: '14px' }}>
          <div style={{ background: 'var(--panel)', padding: '16px', borderRadius: '8px', border: '1px solid var(--line)' }}>
            <strong style={{ display: 'block', fontSize: '14px', marginBottom: '6px' }}>
              Use multiple tags when needed
            </strong>
            <p style={{ margin: 0, fontSize: '13px', color: 'var(--muted)', lineHeight: 1.5 }}>
              Example: a Hindi auxiliary with a wrong gender form gets <code>HINDI_LEAKAGE</code> + <code>MORPHOLOGY_DISCORD</code>.
            </p>
          </div>

          <div style={{ background: 'var(--panel)', padding: '16px', borderRadius: '8px', border: '1px solid var(--line)' }}>
            <strong style={{ display: 'block', fontSize: '14px', marginBottom: '6px' }}>
              Prefer specific over generic
            </strong>
            <p style={{ margin: 0, fontSize: '13px', color: 'var(--muted)', lineHeight: 1.5 }}>
              Use <code>ERGATIVE_ALIGNMENT</code> or <code>ORTHOGRAPHY_RETROFLEX</code> when applicable; reserve residual drift tags for edge cases.
            </p>
          </div>

          <div style={{ background: 'var(--panel)', padding: '16px', borderRadius: '8px', border: '1px solid var(--line)' }}>
            <strong style={{ display: 'block', fontSize: '14px', marginBottom: '6px' }}>
              Tags never overwrite text
            </strong>
            <p style={{ margin: 0, fontSize: '13px', color: 'var(--muted)', lineHeight: 1.5 }}>
              Original candidate and corrected values are always preserved immutably in the review audit event.
            </p>
          </div>
        </div>
      </Section>

      {/* Add Tag Modal */}
      {showAddModal && (
        <div
          role="dialog"
          aria-modal="true"
          style={{
            position: 'fixed',
            inset: 0,
            background: 'rgba(0,0,0,0.5)',
            display: 'grid',
            placeItems: 'center',
            zIndex: 1100,
            padding: '16px'
          }}
        >
          <div style={{ background: 'var(--panel)', borderRadius: '12px', padding: '24px', maxWidth: '480px', width: '100%', boxShadow: '0 20px 40px rgba(0,0,0,0.2)' }}>
            <h3 style={{ margin: '0 0 8px 0', fontSize: '18px' }}>Add Taxonomy Error Tag</h3>
            <p style={{ fontSize: '13px', color: 'var(--muted)', margin: '0 0 16px 0' }}>
              Create a new standardized tag for reviewers to categorize translation errors.
            </p>

            <div style={{ marginBottom: '14px' }}>
              <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, marginBottom: '4px' }}>
                Tag Name *
              </label>
              <input
                type="text"
                placeholder="e.g. HONORIFIC_CONCORD"
                value={newTagName}
                onChange={(e) => setNewTagName(e.target.value)}
                style={{ width: '100%', padding: '8px 12px', borderRadius: '6px', border: '1px solid var(--line)' }}
              />
            </div>

            <div style={{ marginBottom: '14px' }}>
              <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, marginBottom: '4px' }}>
                Description *
              </label>
              <textarea
                rows={2}
                placeholder="Explain the linguistic condition this tag identifies..."
                value={newTagDesc}
                onChange={(e) => setNewTagDesc(e.target.value)}
                style={{ width: '100%', padding: '8px 12px', borderRadius: '6px', border: '1px solid var(--line)', fontSize: '13px' }}
              />
            </div>

            <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '12px', marginBottom: '18px' }}>
              <div>
                <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, marginBottom: '4px' }}>
                  Gate Severity
                </label>
                <select
                  value={newTagSeverity}
                  onChange={(e) => setNewTagSeverity(e.target.value as any)}
                  style={{ width: '100%', padding: '8px 10px', borderRadius: '6px', border: '1px solid var(--line)' }}
                >
                  <option value="hard">Hard Gate (Blocks Gold)</option>
                  <option value="medium">Medium Warning</option>
                  <option value="soft">Soft Dialect Variant</option>
                </select>
              </div>

              <div>
                <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, marginBottom: '4px' }}>
                  Grammar Rule Ref
                </label>
                <input
                  type="text"
                  placeholder="Chatak (1959) §..."
                  value={newTagRule}
                  onChange={(e) => setNewTagRule(e.target.value)}
                  style={{ width: '100%', padding: '8px 10px', borderRadius: '6px', border: '1px solid var(--line)', fontSize: '13px' }}
                />
              </div>
            </div>

            <div style={{ display: 'flex', justifyContent: 'flex-end', gap: '10px' }}>
              <Button variant="secondary" onClick={() => setShowAddModal(false)}>
                Cancel
              </Button>
              <Button variant="primary" onClick={handleCreateTag} disabled={!newTagName.trim()}>
                Create Tag
              </Button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};
