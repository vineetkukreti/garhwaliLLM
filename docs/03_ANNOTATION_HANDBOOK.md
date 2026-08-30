# Translation Annotation Handbook

## 1. Objective

Produce a natural target sentence that preserves the source meaning, intent, entities, numbers, polarity, register, and culturally relevant information. A good translation is not necessarily word-for-word.

## 2. Workflow

Every gold record follows:

```text
translator -> independent reviewer -> correction -> adjudicator when disputed
```

Benchmark records require two independent translations or one translation plus a rigorous independent review. The benchmark translator must not see model output.

## 3. Translator rules

### Meaning

- Translate all meaning and only the meaning present.
- Preserve negation, uncertainty, tense/aspect, modality, questions, commands, and politeness.
- Do not add explanations, cultural notes, or facts.
- When the source is ambiguous, translate the same ambiguity when possible and flag it.

### Naturalness

- Write how a fluent speaker would naturally say the sentence.
- Avoid Hindi-shaped Garhwali if a natural Garhwali construction exists.
- Avoid replacing unfamiliar Garhwali with Hindi solely for convenience.
- Preserve code mixing only when it reflects the source or accepted community usage.

### Names, numbers, and technical terms

- Preserve personal and place names; transliterate only according to the project policy.
- Preserve numeric value exactly.
- Convert units only if the task explicitly requires localization; otherwise retain them.
- For a technical term without a stable Garhwali equivalent, use the most natural community practice and flag `terminology_review`.

### Dialect

- Select your dialect/region label.
- Do not imitate a dialect you do not speak.
- Do not “correct” another valid dialect into yours during review; mark `accepted_variant` when meaning and naturalness are valid.
- If the project requests a neutral/standard form, produce it in `target_text_norm` while preserving the original dialectal form in `target_text_raw` only under an approved normalization policy.

### Spelling

- Use Devanagari.
- Preserve meaningful characters such as retroflex lateral forms where appropriate.
- Follow the current orthography sheet.
- Flag uncertain spellings instead of guessing silently.

## 4. Error taxonomy

Reviewers label one or more errors:

- `mistranslation`: meaning changed.
- `omission`: source meaning missing.
- `addition`: information added.
- `negation`: polarity changed or lost.
- `entity`: person/place/organization incorrect.
- `number_unit`: number, date, currency, quantity, or unit incorrect.
- `tense_aspect`: temporal/aspectual meaning incorrect.
- `agreement`: gender, number, person, or case problem.
- `terminology`: inappropriate word/term.
- `register`: politeness/formality mismatch.
- `dialect_mismatch`: incorrectly labeled or unnatural dialect mixing.
- `orthography`: spelling/script problem without meaning change.
- `fluency`: unnatural target grammar/order.
- `source_error`: source itself is broken or ambiguous.
- `rights_or_pii`: record cannot be admitted.

Severity:

- **Critical:** reverses meaning, creates harmful instruction, corrupts essential number/entity, or is incomprehensible.
- **Major:** meaning is materially wrong/incomplete and requires substantive correction.
- **Minor:** meaning is preserved but naturalness, spelling, punctuation, or local phrasing needs a small correction.

## 5. Scoring

### Adequacy (meaning)


| Score | Definition                                              |
| ------: | --------------------------------------------------------- |
|     5 | All meaning preserved accurately                        |
|     4 | Nearly all meaning; one minor issue                     |
|     3 | Main meaning present but meaningful detail lost/changed |
|     2 | Only some meaning preserved                             |
|     1 | Unrelated, reversed, or incomprehensible                |

### Fluency (target naturalness)


| Score | Definition                                     |
| ------: | ------------------------------------------------ |
|     5 | Fully natural for the labeled variety/register |
|     4 | Natural with a small issue                     |
|     3 | Understandable but noticeably non-native       |
|     2 | Difficult or substantially ungrammatical       |
|     1 | Not usable target-language text                |

Gold acceptance requires adequacy >= 4 and fluency >= 4, no unresolved critical error, and approved rights.

## 6. Review form

For every record, the reviewer answers:

1. Is the source actually the labeled language?
2. Is the target actually the labeled language?
3. Is all meaning preserved?
4. Is anything added?
5. Are negation, names, numbers, dates, and units correct?
6. Is the target natural for the stated dialect/register?
7. Is spelling acceptable under the project policy?
8. Does it contain personal or sensitive information?
9. Accept, edit, reject, or escalate?

## 7. Calibration

Before production annotation:

1. All annotators translate the same 50 items.
2. The language lead compares disagreements.
3. The team updates examples and terminology.
4. Annotators complete another 20-item qualification set.
5. Admit annotators who meet the agreed acceptance threshold.

Repeat a 20-item calibration every two weeks or after a guideline change.

## 8. Inter-annotator agreement

Track:

- Acceptance agreement.
- Error-category agreement.
- Adequacy/fluency agreement.
- Edit distance between translator and final adjudicated form.
- Disagreement by dialect and domain.

Use agreement as a process diagnostic, not as pressure to erase legitimate dialect variation.

## 9. Benchmark-specific controls

- Hide model output.
- Hide training-corpus matches.
- Randomize system order during human model comparison.
- Include trap items for number/entity preservation.
- Have at least two qualified raters score each sampled system output.
- Store rater ID and guideline version.
- Adjudicate large disagreements.

## 10. Contributor privacy and consent

- Store public contributor IDs as pseudonyms.
- Keep contact details outside the released corpus.
- Explain intended training, publication, and commercial/research use.
- Provide a withdrawal process for unreleased and future versions.
- Do not collect private conversations or third-party personal data without proper consent.
- Obtain parent/guardian consent for minors; preferably avoid minor speech collection in the first release.

## 11. Annotation pilot acceptance gate

After the first 200 records:

- Audit all license fields.
- Double-review at least 50.
- List the 20 most common disagreements.
- Update the orthography and terminology sheets.
- Estimate annotation time and cost.
- Do not scale collection until the process produces consistent records.
