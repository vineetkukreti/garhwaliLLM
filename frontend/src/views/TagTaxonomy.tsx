import React from 'react';
import { PageTitle } from '../components/common/PageTitle';
import { Section } from '../components/common/Section';
import { Button } from '../components/common/Button';
import { Tag } from '../components/common/Tag';
import { ERROR_TAG_TAXONOMY } from '../data/sampleCorpus';

export const TagTaxonomy: React.FC = () => {
  return (
    <div className="tag-taxonomy-view">
      <PageTitle
        eyebrow="ADMIN / TAXONOMY"
        title="Error-Tag Taxonomy"
        subtitle="A shared linguistic taxonomy turns human corrections into structured quality signals for model fine-tuning."
        action={<Button variant="primary">Add Tag <span>+</span></Button>}
      />

      <div className="taxonomy-grid">
        {ERROR_TAG_TAXONOMY.map((tag) => (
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
