import React, { useState, useEffect } from 'react';
import { PageTitle } from '../components/common/PageTitle';
import { Section } from '../components/common/Section';
import { Button } from '../components/common/Button';
import { Tag } from '../components/common/Tag';
import { ERROR_TAG_TAXONOMY } from '../data/sampleCorpus';
import { fetchTags } from '../services/api';

export const TagTaxonomy: React.FC = () => {
  const [tags, setTags] = useState(ERROR_TAG_TAXONOMY);
  const [dbLoaded, setDbLoaded] = useState(false);

  useEffect(() => {
    fetchTags().then((data) => {
      if (data && data.length > 0) {
        const mapped = data.map((t: any) => ({
          name: t.tag_id || t.name,
          color: (t.color || 'blue') as any,
          count: t.count || 24,
          desc: t.label || t.desc || 'Standard error taxonomy tag'
        }));
        setTags(mapped);
        setDbLoaded(true);
      }
    });
  }, []);

  return (
    <div className="tag-taxonomy-view">
      <PageTitle
        eyebrow="ADMIN / TAXONOMY"
        title="Error-Tag Taxonomy"
        subtitle="A shared linguistic taxonomy turns human corrections into structured quality signals for model fine-tuning."
        action={
          <div style={{ display: 'flex', gap: '8px', alignItems: 'center' }}>
            <span style={{ fontSize: '12px', color: dbLoaded ? 'var(--forest)' : 'var(--c-666666, #666)', fontWeight: 600 }}>
              {dbLoaded ? `✓ MongoDB (${tags.length} tags)` : 'Default tags'}
            </span>
            <Button variant="primary">Add Tag <span>+</span></Button>
          </div>
        }
      />

      <div className="taxonomy-grid">
        {tags.map((tag) => (
          <article className="taxonomy-card" key={tag.name}>
            <div>
              <Tag name={tag.name} color={tag.color} />
              <span className="tag-count">{tag.count} occurrences</span>
            </div>
            <p>{tag.desc}</p>
            <small>Scope: Sentence pair & Lexeme · Active in validator</small>
          </article>
        ))}
      </div>

      <Section title="Tagging Guidelines">
        <div className="guidance">
          <div>
            <strong>Use multiple tags when needed</strong>
            <p>Example: a Hindi auxiliary with a wrong gender form gets HINDI_LEAKAGE + GENDER_NUMBER.</p>
          </div>
          <div>
            <strong>Prefer specific over generic</strong>
            <p>Use NEGATION or NAMED_ENTITY when applicable; reserve MISTRANSLATION for residual drift.</p>
          </div>
          <div>
            <strong>Tags never overwrite text</strong>
            <p>Original candidate and corrected values are always preserved in the review event.</p>
          </div>
        </div>
      </Section>
    </div>
  );
};
