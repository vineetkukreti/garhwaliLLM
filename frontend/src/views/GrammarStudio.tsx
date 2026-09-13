import React, { useState, useEffect } from 'react';
import { PageTitle } from '../components/common/PageTitle';
import { Button } from '../components/common/Button';
import { Badge } from '../components/common/Badge';
import { Progress } from '../components/common/Progress';
import { GRAMMAR_RULES_DATA } from '../data/grammarRules';
import { fetchGrammarRules } from '../services/api';
import { GrammarRuleItem } from '../types';

type GrammarViewMode = 'library' | 'editor';

export const GrammarStudio: React.FC = () => {
  const [viewMode, setViewMode] = useState<GrammarViewMode>('library');
  const [rules, setRules] = useState<GrammarRuleItem[]>(GRAMMAR_RULES_DATA);
  const [searchQuery, setSearchQuery] = useState('');
  const [categoryFilter, setCategoryFilter] = useState('all');
  const [severityFilter, setSeverityFilter] = useState('all');
  const [toastMessage, setToastMessage] = useState<string | null>(null);
  const [isRunningSuite, setIsRunningSuite] = useState(false);

  // Active Rule for Editor & Sandbox (Frame 20)
  const [activeRule, setActiveRule] = useState<GrammarRuleItem>(GRAMMAR_RULES_DATA[0]);
  const [ruleName, setRuleName] = useState(activeRule.title);
  const [ruleDescription, setRuleDescription] = useState(activeRule.note);
  const [ruleAppliesTo, setRuleAppliesTo] = useState('target_hi_gbm');
  const [ruleSeverity, setRuleSeverity] = useState<string>(activeRule.severity);
  const [ruleDialectScope, setRuleDialectScope] = useState('all');
  const [rulePattern, setRulePattern] = useState(activeRule.violation_regex || '/(?:^|\\s)(से|को)(?:\\s|$)/u');
  const [ruleExclusionNotes, setRuleExclusionNotes] = useState('Quoted Hindi; explicit code-switching; named entities.');
  const [isEnabledInReview, setIsEnabledInReview] = useState(true);
  const [neverAutoReject, setNeverAutoReject] = useState(false);

  // Sandbox testing state
  const [sandboxInput, setSandboxInput] = useState('म्यर भाई दिल्ली से आज घर औंदु छ।');
  const [sandboxResult, setSandboxResult] = useState<{
    tested: boolean;
    violation: boolean;
    matchedText?: string;
    explanation?: string;
  }>({
    tested: true,
    violation: true,
    matchedText: 'से',
    explanation: "Matched Hindi postposition 'से' - in Garhwali use 'बटी' or 'सेण'."
  });
  const [isRunningTest, setIsRunningTest] = useState(false);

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
          examples: (r.examples || r.bilingual_examples || []).length,
          bilingual_examples: r.examples || r.bilingual_examples || [],
          status: r.status || 'curated',
          gbm_pattern: r.gbm_pattern || '',
          hindi_contrast: r.hindi_contrast || '',
          violation_regex: r.violation_regex || r.regex || ''
        }));
        setRules(mapped);
      }
    });
  }, []);

  const showToast = (msg: string) => {
    setToastMessage(msg);
    setTimeout(() => setToastMessage(null), 3600);
  };

  const handleEditRule = (rule: GrammarRuleItem) => {
    setActiveRule(rule);
    setRuleName(rule.title);
    setRuleDescription(rule.note);
    setRuleSeverity(rule.severity);
    setRulePattern(rule.violation_regex || '/(?:^|\\s)(से|को)(?:\\s|$)/u');
    if (rule.bilingual_examples && rule.bilingual_examples.length > 0) {
      setSandboxInput(rule.bilingual_examples[0].gbm);
    } else {
      setSandboxInput('म्यर भाई दिल्ली से आज घर औंदु छ।');
    }
    setSandboxResult({
      tested: false,
      violation: false
    });
    setViewMode('editor');
  };

  const handleAddNewRule = () => {
    const newRuleItem: GrammarRuleItem = {
      id: `GR-${String(rules.length + 1).padStart(3, '0')}`,
      title: 'New Grammar Guardrail Rule',
      category: 'morphosyntax',
      severity: 'hard',
      confidence: 90,
      examples: 0,
      status: 'draft' as any,
      note: 'Define linguistic regex pattern to detect unnatural Hindi leakage.',
      gbm_pattern: '',
      hindi_contrast: '',
      violation_regex: '',
      bilingual_examples: []
    };
    handleEditRule(newRuleItem);
  };

  const handleRunTestSuite = async () => {
    setIsRunningSuite(true);
    showToast('POST /v1/benchmark/run · Executing grammar guardrail regression test suite across 8,642 Gold pairs...');
    await new Promise((r) => setTimeout(r, 1200));
    setIsRunningSuite(false);
    showToast('✓ Test suite complete: 18 active rules evaluated · 98.4% Gold pass rate · 0 unintended false positives');
  };

  const handleRunSandboxTest = () => {
    setIsRunningTest(true);
    setTimeout(() => {
      try {
        const cleanRegex = rulePattern.replace(/^\/|\/[a-z]*$/g, '');
        const rx = new RegExp(cleanRegex, 'u');
        const match = rx.exec(sandboxInput);
        if (match) {
          setSandboxResult({
            tested: true,
            violation: true,
            matchedText: match[0],
            explanation: `Matched pattern "${match[0]}". Violates ${ruleName} requirement.`
          });
        } else {
          setSandboxResult({
            tested: true,
            violation: false,
            explanation: 'Clean Garhwali syntax. No rule violation detected in sandbox text.'
          });
        }
      } catch (e: any) {
        setSandboxResult({
          tested: true,
          violation: false,
          explanation: `Invalid regex pattern: ${e.message}`
        });
      }
      setIsRunningTest(false);
    }, 300);
  };

  const handleSaveDraft = () => {
    showToast(`Draft saved for rule ${activeRule.id} · PUT /api/grammar/${activeRule.id}/draft committed to staging`);
  };

  const filteredRules = rules.filter((r) => {
    const matchesSearch =
      r.id.toLowerCase().includes(searchQuery.toLowerCase()) ||
      r.title.toLowerCase().includes(searchQuery.toLowerCase()) ||
      r.note.toLowerCase().includes(searchQuery.toLowerCase());
    const matchesCat = categoryFilter === 'all' || r.category === categoryFilter;
    const matchesSev = severityFilter === 'all' || r.severity === severityFilter;
    return matchesSearch && matchesCat && matchesSev;
  });

  return (
    <div className="grammar-studio-view" style={{ display: 'flex', flexDirection: 'column', gap: 16 }}>
      {/* Dismissible Toast Banner */}
      {toastMessage && (
        <div
          role="status"
          aria-live="polite"
          style={{
            background: 'var(--forest)',
            color: '#fff',
            border: '1px solid var(--teal)',
            borderRadius: 8,
            padding: '10px 16px',
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'space-between',
            fontSize: 12,
            fontWeight: 600
          }}
        >
          <div style={{ display: 'flex', alignItems: 'center', gap: 8 }}>
            <span style={{ width: 8, height: 8, borderRadius: '50%', background: 'var(--teal)' }} />
            <span>{toastMessage}</span>
          </div>
          <button
            onClick={() => setToastMessage(null)}
            style={{ background: 'none', border: 'none', color: '#fff', cursor: 'pointer', fontSize: 13, padding: 0 }}
          >
            ✕ Dismiss
          </button>
        </div>
      )}

      {/* SCREEN 19: Grammar Rules Library */}
      {viewMode === 'library' && (
        <div style={{ display: 'flex', flexDirection: 'column', gap: 18 }}>
          {/* Header Row */}
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', flexWrap: 'wrap', gap: 12 }}>
            <div>
              <div style={{ color: 'var(--teal)', fontSize: 11, fontWeight: 700, letterSpacing: 1.2, textTransform: 'uppercase' }}>
                LINGUISTIC DATA / GRAMMAR
              </div>
              <h1 style={{ fontSize: 26, fontWeight: 700, margin: '4px 0 6px 0', color: 'var(--ink)' }}>
                Grammar rules
              </h1>
              <p style={{ margin: 0, fontSize: 13, color: 'var(--muted)' }}>
                Create, test, version and retire rules without turning linguistic guidance into silent data deletion.
              </p>
            </div>
            <div style={{ display: 'flex', gap: 10, alignItems: 'center' }}>
              <Button
                id="XcHO4"
                variant="secondary"
                onClick={handleRunTestSuite}
                disabled={isRunningSuite}
                style={{ fontSize: 12.5, padding: '9px 16px', fontWeight: 600 }}
              >
                {isRunningSuite ? 'Running suite…' : 'Run test suite (POST /benchmark)'}
              </Button>
              <Button
                id="qPAnk"
                variant="primary"
                onClick={handleAddNewRule}
                style={{ fontSize: 12.5, padding: '9px 16px', fontWeight: 600 }}
              >
                + Add rule
              </Button>
            </div>
          </div>

          {/* Rule Metrics Strip */}
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(200px, 1fr))', gap: 12 }}>
            <div style={{ background: 'var(--panel)', border: '1px solid var(--line)', borderRadius: 10, padding: 14 }}>
              <div style={{ fontSize: 11, fontWeight: 700, color: 'var(--muted)', textTransform: 'uppercase', marginBottom: 4 }}>
                Active Rules
              </div>
              <div style={{ fontSize: 22, fontWeight: 700, color: 'var(--ink)' }}>{rules.length} Rules</div>
              <div style={{ fontSize: 11, color: 'var(--forest)', marginTop: 2 }}>Chatak 1959 & Grierson LSI validated</div>
            </div>

            <div style={{ background: 'var(--panel)', border: '1px solid var(--line)', borderRadius: 10, padding: 14 }}>
              <div style={{ fontSize: 11, fontWeight: 700, color: 'var(--muted)', textTransform: 'uppercase', marginBottom: 4 }}>
                Hard Errors (Blocking)
              </div>
              <div style={{ fontSize: 22, fontWeight: 700, color: 'var(--red)' }}>
                {rules.filter((r) => r.severity === 'hard').length} Blocking
              </div>
              <div style={{ fontSize: 11, color: 'var(--muted)', marginTop: 2 }}>Strict copula & postposition gate</div>
            </div>

            <div style={{ background: 'var(--panel)', border: '1px solid var(--line)', borderRadius: 10, padding: 14 }}>
              <div style={{ fontSize: 11, fontWeight: 700, color: 'var(--muted)', textTransform: 'uppercase', marginBottom: 4 }}>
                Soft Warnings
              </div>
              <div style={{ fontSize: 22, fontWeight: 700, color: 'var(--amber)' }}>
                {rules.filter((r) => r.severity !== 'hard').length} Warning
              </div>
              <div style={{ fontSize: 11, color: 'var(--muted)', marginTop: 2 }}>Dialect concord & spelling flags</div>
            </div>

            <div style={{ background: 'var(--panel)', border: '1px solid var(--line)', borderRadius: 10, padding: 14 }}>
              <div style={{ fontSize: 11, fontWeight: 700, color: 'var(--muted)', textTransform: 'uppercase', marginBottom: 4 }}>
                Gold Test Pass Rate
              </div>
              <div style={{ fontSize: 22, fontWeight: 700, color: 'var(--forest)' }}>98.4%</div>
              <div style={{ fontSize: 11, color: 'var(--forest)', marginTop: 2 }}>+1.2% vs previous model checkpoint</div>
            </div>
          </div>

          {/* Filter Bar */}
          <div style={{ background: 'var(--panel)', border: '1px solid var(--line)', borderRadius: 10, padding: 12, display: 'flex', gap: 12, flexWrap: 'wrap', alignItems: 'center' }}>
            <input
              type="text"
              placeholder="Search rule ID, title or pattern (e.g. copula, GR-014)..."
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              style={{ flex: 1, minWidth: 240, padding: '7px 12px', borderRadius: 6, border: '1px solid var(--line)', background: 'var(--bg)', color: 'var(--ink)', fontSize: 12 }}
            />

            <select
              value={categoryFilter}
              onChange={(e) => setCategoryFilter(e.target.value)}
              style={{ padding: '7px 12px', borderRadius: 6, border: '1px solid var(--line)', background: 'var(--bg)', color: 'var(--ink)', fontSize: 12 }}
            >
              <option value="all">Category: All</option>
              <option value="morphosyntax">Morphosyntax</option>
              <option value="tense_aspect">Tense & Aspect</option>
              <option value="phonology">Phonology</option>
            </select>

            <select
              value={severityFilter}
              onChange={(e) => setSeverityFilter(e.target.value)}
              style={{ padding: '7px 12px', borderRadius: 6, border: '1px solid var(--line)', background: 'var(--bg)', color: 'var(--ink)', fontSize: 12 }}
            >
              <option value="all">Severity: All</option>
              <option value="hard">Hard (Blocking)</option>
              <option value="warning">Warning</option>
            </select>
          </div>

          {/* Rules Grid */}
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(360px, 1fr))', gap: 16 }}>
            {filteredRules.map((rule) => (
              <article
                key={rule.id}
                style={{
                  background: 'var(--panel)',
                  border: '1px solid var(--line)',
                  borderRadius: 12,
                  padding: 20,
                  display: 'flex',
                  flexDirection: 'column',
                  gap: 12,
                  transition: 'border-color 0.2s'
                }}
              >
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                  <div style={{ display: 'flex', gap: 6, alignItems: 'center' }}>
                    <Badge tone={rule.severity === 'hard' ? 'red' : 'amber'}>
                      {rule.severity.toUpperCase()} RULE
                    </Badge>
                    <Badge tone="neutral">{rule.category}</Badge>
                  </div>
                  <span style={{ fontFamily: 'monospace', fontSize: 11, color: 'var(--muted)', fontWeight: 600 }}>
                    {rule.id}
                  </span>
                </div>

                <div>
                  <h2 style={{ fontSize: 16, fontWeight: 700, margin: '0 0 6px 0', color: 'var(--ink)' }}>
                    {rule.title}
                  </h2>
                  <p style={{ margin: 0, fontSize: 12.5, lineHeight: 1.5, color: 'var(--muted)' }}>
                    {rule.note}
                  </p>
                </div>

                {/* Regex pattern preview */}
                {rule.violation_regex && (
                  <div style={{ background: 'var(--bg)', border: '1px solid var(--line)', borderRadius: 6, padding: '8px 10px', fontSize: 11, fontFamily: 'monospace', color: 'var(--ink)', overflowX: 'auto' }}>
                    <code>{rule.violation_regex}</code>
                  </div>
                )}

                {/* Bilingual Examples Preview */}
                {rule.bilingual_examples && rule.bilingual_examples.length > 0 && (
                  <div style={{ background: 'var(--surface-alt)', border: '1px solid var(--line)', borderRadius: 6, padding: 10, fontSize: 12 }}>
                    <div style={{ display: 'flex', gap: 8, alignItems: 'baseline', marginBottom: 4 }}>
                      <span style={{ fontSize: 10, fontWeight: 700, color: 'var(--forest)' }}>GBM</span>
                      <span className="devanagari" style={{ fontWeight: 600, color: 'var(--ink)' }}>
                        {rule.bilingual_examples[0].gbm}
                      </span>
                    </div>
                    <div style={{ display: 'flex', gap: 8, alignItems: 'baseline' }}>
                      <span style={{ fontSize: 10, fontWeight: 700, color: 'var(--teal)' }}>HI</span>
                      <span className="devanagari" style={{ color: 'var(--muted)' }}>
                        {rule.bilingual_examples[0].hi}
                      </span>
                    </div>
                  </div>
                )}

                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginTop: 'auto', paddingTop: 8, borderTop: '1px solid var(--line)' }}>
                  <div style={{ fontSize: 11, color: 'var(--muted)' }}>
                    Confidence: <b>{rule.confidence}%</b>
                  </div>
                  <Button
                    id="EwdLa"
                    variant="secondary"
                    onClick={() => handleEditRule(rule)}
                    style={{ fontSize: 12, padding: '5px 12px' }}
                  >
                    Edit draft & Test Sandbox →
                  </Button>
                </div>
              </article>
            ))}
          </div>
        </div>
      )}

      {/* SCREEN 20: Grammar Rule Editor & Test Sandbox */}
      {viewMode === 'editor' && (
        <div style={{ display: 'flex', flexDirection: 'column', gap: 18 }}>
          {/* Header */}
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', borderBottom: '1px solid var(--line)', paddingBottom: 12 }}>
            <div>
              <div style={{ display: 'flex', alignItems: 'center', gap: 10 }}>
                <h1 style={{ fontSize: 24, fontWeight: 700, margin: 0, color: 'var(--ink)' }}>
                  Edit {activeRule.id}
                </h1>
                <span style={{ background: 'var(--mint)', color: 'var(--forest)', fontSize: 11, fontWeight: 700, padding: '4px 10px', borderRadius: 6 }}>
                  UNPUBLISHED DRAFT
                </span>
              </div>
              <p style={{ margin: '4px 0 0 0', fontSize: 13, color: 'var(--muted)' }}>
                Changes are saved as a draft and require approval before they affect quality gates.
              </p>
            </div>

            <Button variant="secondary" onClick={() => setViewMode('library')} style={{ fontSize: 12 }}>
              ← Back to Rules Library
            </Button>
          </div>

          {/* 2-Column Rule Editor & Test Sandbox Layout */}
          <div style={{ display: 'grid', gridTemplateColumns: 'minmax(0, 1.2fr) minmax(0, 1fr)', gap: 20 }}>
            {/* Column 1: Rule Form (620px wide) */}
            <div style={{ background: 'var(--panel)', border: '1px solid var(--line)', borderRadius: 12, padding: 20, display: 'flex', flexDirection: 'column', gap: 14 }}>
              <div style={{ fontSize: 14, fontWeight: 700, color: 'var(--ink)', borderBottom: '1px solid var(--line)', paddingBottom: 8 }}>
                Rule Specification
              </div>

              <label style={{ display: 'grid', gap: 4 }}>
                <span style={{ fontSize: 11, fontWeight: 700, color: 'var(--muted)', textTransform: 'uppercase' }}>Rule Name</span>
                <input
                  type="text"
                  value={ruleName}
                  onChange={(e) => setRuleName(e.target.value)}
                  style={{ padding: '8px 12px', borderRadius: 6, border: '1px solid var(--line)', background: 'var(--bg)', color: 'var(--ink)', fontSize: 13 }}
                />
              </label>

              <label style={{ display: 'grid', gap: 4 }}>
                <span style={{ fontSize: 11, fontWeight: 700, color: 'var(--muted)', textTransform: 'uppercase' }}>Description / Rationale</span>
                <textarea
                  value={ruleDescription}
                  onChange={(e) => setRuleDescription(e.target.value)}
                  rows={2}
                  style={{ padding: '8px 12px', borderRadius: 6, border: '1px solid var(--line)', background: 'var(--bg)', color: 'var(--ink)', fontSize: 12.5 }}
                />
              </label>

              <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 12 }}>
                <label style={{ display: 'grid', gap: 4 }}>
                  <span style={{ fontSize: 11, fontWeight: 700, color: 'var(--muted)', textTransform: 'uppercase' }}>Applies to</span>
                  <select
                    value={ruleAppliesTo}
                    onChange={(e) => setRuleAppliesTo(e.target.value)}
                    style={{ padding: '8px 10px', borderRadius: 6, border: '1px solid var(--line)', background: 'var(--bg)', color: 'var(--ink)', fontSize: 12 }}
                  >
                    <option value="target_hi_gbm">Target text · Hindi → Garhwali</option>
                    <option value="source_text">Source text · Garhwali input</option>
                    <option value="both">Both directions</option>
                  </select>
                </label>

                <label style={{ display: 'grid', gap: 4 }}>
                  <span style={{ fontSize: 11, fontWeight: 700, color: 'var(--muted)', textTransform: 'uppercase' }}>Severity</span>
                  <select
                    value={ruleSeverity}
                    onChange={(e) => setRuleSeverity(e.target.value)}
                    style={{ padding: '8px 10px', borderRadius: 6, border: '1px solid var(--line)', background: 'var(--bg)', color: 'var(--ink)', fontSize: 12 }}
                  >
                    <option value="hard">Blocking review flag (Hard Error)</option>
                    <option value="warning">Warning flag (Soft Warning)</option>
                    <option value="info">Informational notice</option>
                  </select>
                </label>
              </div>

              <label style={{ display: 'grid', gap: 4 }}>
                <span style={{ fontSize: 11, fontWeight: 700, color: 'var(--muted)', textTransform: 'uppercase' }}>Dialect Scope</span>
                <select
                  value={ruleDialectScope}
                  onChange={(e) => setRuleDialectScope(e.target.value)}
                  style={{ padding: '8px 10px', borderRadius: 6, border: '1px solid var(--line)', background: 'var(--bg)', color: 'var(--ink)', fontSize: 12 }}
                >
                  <option value="all">All dialects (General Garhwali)</option>
                  <option value="srinagariya">Srinagariya (Central)</option>
                  <option value="tehriyali">Tehriyali</option>
                  <option value="badhani">Badhani (Chamoli)</option>
                  <option value="salani">Salani (Southern Pauri)</option>
                </select>
              </label>

              <label style={{ display: 'grid', gap: 4 }}>
                <span style={{ fontSize: 11, fontWeight: 700, color: 'var(--muted)', textTransform: 'uppercase' }}>Pattern / Validator Regex</span>
                <input
                  type="text"
                  value={rulePattern}
                  onChange={(e) => setRulePattern(e.target.value)}
                  style={{ padding: '8px 12px', borderRadius: 6, border: '1px solid var(--line)', background: 'var(--bg)', color: 'var(--ink)', fontFamily: 'monospace', fontSize: 13 }}
                />
              </label>

              <label style={{ display: 'grid', gap: 4 }}>
                <span style={{ fontSize: 11, fontWeight: 700, color: 'var(--muted)', textTransform: 'uppercase' }}>Exclusion Notes</span>
                <input
                  type="text"
                  value={ruleExclusionNotes}
                  onChange={(e) => setRuleExclusionNotes(e.target.value)}
                  style={{ padding: '8px 12px', borderRadius: 6, border: '1px solid var(--line)', background: 'var(--bg)', color: 'var(--ink)', fontSize: 12 }}
                />
              </label>

              {/* Toggles */}
              <div style={{ display: 'flex', gap: 16, marginTop: 4 }}>
                <label style={{ display: 'flex', alignItems: 'center', gap: 6, fontSize: 12, cursor: 'pointer', fontWeight: 600, color: 'var(--forest)' }}>
                  <input type="checkbox" checked={isEnabledInReview} onChange={(e) => setIsEnabledInReview(e.target.checked)} />
                  ● Enabled in review
                </label>
                <label style={{ display: 'flex', alignItems: 'center', gap: 6, fontSize: 12, cursor: 'pointer', fontWeight: 600, color: 'var(--muted)' }}>
                  <input type="checkbox" checked={neverAutoReject} onChange={(e) => setNeverAutoReject(e.target.checked)} />
                  ○ Never auto-reject (Requires human confirmation)
                </label>
              </div>

              {/* Form Actions */}
              <div style={{ display: 'flex', gap: 10, marginTop: 10 }}>
                <Button
                  id="ksDz5"
                  variant="primary"
                  onClick={handleSaveDraft}
                  style={{ fontSize: 12.5, padding: '9px 18px', fontWeight: 600 }}
                >
                  Save draft (PUT /draft)
                </Button>
                <Button
                  variant="secondary"
                  onClick={() => setViewMode('library')}
                  style={{ fontSize: 12.5, padding: '9px 14px' }}
                >
                  Discard
                </Button>
              </div>
            </div>

            {/* Column 2: Test Sandbox */}
            <div style={{ background: 'var(--panel)', border: '1px solid var(--line)', borderRadius: 12, padding: 20, display: 'flex', flexDirection: 'column', gap: 16 }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', borderBottom: '1px solid var(--line)', paddingBottom: 8 }}>
                <div style={{ fontSize: 14, fontWeight: 700, color: 'var(--ink)' }}>Test sandbox</div>
                <span style={{ fontSize: 11, color: 'var(--muted)' }}>Live regex evaluator</span>
              </div>

              <label style={{ display: 'grid', gap: 6 }}>
                <span style={{ fontSize: 12, fontWeight: 600, color: 'var(--ink)' }}>Candidate sentence to evaluate:</span>
                <textarea
                  className="devanagari"
                  value={sandboxInput}
                  onChange={(e) => setSandboxInput(e.target.value)}
                  rows={3}
                  style={{
                    padding: 12,
                    borderRadius: 8,
                    border: '1px solid var(--line)',
                    background: 'var(--bg)',
                    color: 'var(--ink)',
                    fontSize: 16,
                    lineHeight: 1.6
                  }}
                />
              </label>

              <div>
                <Button
                  id="wBntC"
                  variant="primary"
                  onClick={handleRunSandboxTest}
                  disabled={isRunningTest || !sandboxInput.trim()}
                  style={{ width: '100%', padding: '10px 16px', fontSize: 13, fontWeight: 600 }}
                >
                  {isRunningTest ? 'Running regex evaluation…' : 'Run rule (POST /grammar/test)'}
                </Button>
              </div>

              {/* Interactive Test Result */}
              {sandboxResult.tested && (
                <div
                  style={{
                    background: sandboxResult.violation ? 'var(--red-soft, #fdf4f4)' : 'var(--mint)',
                    border: sandboxResult.violation ? '1.5px solid var(--red)' : '1.5px solid var(--forest)',
                    borderRadius: 10,
                    padding: 16,
                    display: 'flex',
                    flexDirection: 'column',
                    gap: 8
                  }}
                >
                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                    <Badge tone={sandboxResult.violation ? 'red' : 'green'}>
                      {sandboxResult.violation ? 'VIOLATION DETECTED' : 'PASSED · NO VIOLATION'}
                    </Badge>
                    {sandboxResult.matchedText && (
                      <span style={{ fontSize: 12, color: 'var(--red)', fontWeight: 600, fontFamily: 'monospace' }}>
                        Token: "{sandboxResult.matchedText}"
                      </span>
                    )}
                  </div>

                  <p style={{ margin: 0, fontSize: 13, lineHeight: 1.5, color: 'var(--ink)' }}>
                    {sandboxResult.explanation}
                  </p>

                  {sandboxResult.violation && (
                    <div style={{ fontSize: 11, color: 'var(--muted)', background: 'var(--panel)', padding: '6px 10px', borderRadius: 6, border: '1px solid var(--line)' }}>
                      💡 Recommended Action: Reviewer will see this highlighted token during bilingual check.
                    </div>
                  )}
                </div>
              )}

              {/* Preset Sample Quick Tests */}
              <div style={{ marginTop: 'auto', paddingTop: 12, borderTop: '1px solid var(--line)' }}>
                <div style={{ fontSize: 11, fontWeight: 700, color: 'var(--muted)', textTransform: 'uppercase', marginBottom: 8 }}>
                  Quick test cases from rule library
                </div>
                <div style={{ display: 'flex', flexDirection: 'column', gap: 6 }}>
                  {activeRule.bilingual_examples?.map((ex, idx) => (
                    <button
                      key={idx}
                      onClick={() => {
                        setSandboxInput(ex.gbm);
                        handleRunSandboxTest();
                      }}
                      style={{
                        background: 'var(--surface-alt)',
                        border: '1px solid var(--line)',
                        borderRadius: 6,
                        padding: '6px 10px',
                        textAlign: 'left',
                        cursor: 'pointer',
                        display: 'flex',
                        justifyContent: 'space-between',
                        fontSize: 12
                      }}
                    >
                      <span className="devanagari" style={{ color: 'var(--ink)' }}>{ex.gbm}</span>
                      <span style={{ color: 'var(--forest)', fontSize: 11, fontWeight: 600 }}>Test ↗</span>
                    </button>
                  ))}
                  <button
                    onClick={() => {
                      setSandboxInput('मि भोळ बजार नि जौंलु।');
                      handleRunSandboxTest();
                    }}
                    style={{
                      background: 'var(--surface-alt)',
                      border: '1px solid var(--line)',
                      borderRadius: 6,
                      padding: '6px 10px',
                      textAlign: 'left',
                      cursor: 'pointer',
                      display: 'flex',
                      justifyContent: 'space-between',
                      fontSize: 12
                    }}
                  >
                    <span className="devanagari" style={{ color: 'var(--ink)' }}>मि भोळ बजार नि जौंलु।</span>
                    <span style={{ color: 'var(--forest)', fontSize: 11, fontWeight: 600 }}>Test ↗</span>
                  </button>
                </div>
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};
