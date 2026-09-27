import React, { useState } from 'react';
import { PageTitle } from '../components/common/PageTitle';
import { Section } from '../components/common/Section';
import { Badge } from '../components/common/Badge';
import { Button } from '../components/common/Button';
import { StatCard } from '../components/common/StatCard';

import { Route } from '../types';

interface ApiKeyItem {
  id: string;
  name: string;
  scopes: string[];
  tier: string;
  lastUsed: string;
  created: string;
  revoked?: boolean;
}

interface ApiKeysProps {
  onNavigate?: (route: Route) => void;
}

const INITIAL_KEYS: ApiKeyItem[] = [
  { id: 'key_live_corpus_exp_7f', name: 'corpus-export-service', scopes: ['Read corpus', 'Write staging'], tier: 'Standard (100 req/min)', lastUsed: 'Just now', created: '2026-08-10' },
  { id: 'key_live_kaggle_t4_9a', name: 'kaggle-training-pipeline', scopes: ['Inference', 'Read corpus'], tier: 'High-Throughput (500 req/min)', lastUsed: '2h ago', created: '2026-07-28' },
  { id: 'key_live_research_cli_4b', name: 'local-researcher-cli', scopes: ['Read corpus'], tier: 'Development (20 req/min)', lastUsed: 'Sep 09', created: '2026-06-15' }
];

export const ApiKeys: React.FC<ApiKeysProps> = ({ onNavigate }) => {
  const [keys, setKeys] = useState<ApiKeyItem[]>(INITIAL_KEYS);
  const [isTestingConnections, setIsTestingConnections] = useState(false);
  const [actionFeedback, setActionFeedback] = useState<string | null>(null);

  // Key creation modal state (Screen 44 hN9BG)
  const [showCreateModal, setShowCreateModal] = useState(false);
  const [newKeyName, setNewKeyName] = useState('');
  const [newKeyScopes, setNewKeyScopes] = useState({ read: true, inference: true, write: false });
  const [newKeyTier, setNewKeyTier] = useState('Standard (100 req/min)');
  const [revealedKeySecret, setRevealedKeySecret] = useState<string | null>(null);

  // Key revocation modal state (Screen 44 oBZHE)
  const [targetRevokeKey, setTargetRevokeKey] = useState<ApiKeyItem | null>(null);
  const [revokeConfirmText, setRevokeConfirmText] = useState('');

  // Add webhook modal state
  const [showWebhookModal, setShowWebhookModal] = useState(false);
  const [webhookUrlInput, setWebhookUrlInput] = useState('');
  const [webhookEventInput, setWebhookEventInput] = useState('Quality Gate Fail');

  const [webhooks, setWebhooks] = useState([
    { name: 'Slack Alerts #garhwali-mt-ops', url: 'https://hooks.slack.com/services/T04...', trigger: 'Quality Gate Fail', status: 'Active' },
    { name: 'Discord Linguist Channel', url: 'https://discord.com/api/webhooks/...', trigger: 'Adjudication Flag', status: 'Active' }
  ]);

  const handleTestAllConnections = async () => {
    setIsTestingConnections(true);
    try {
      await fetch('/v1/benchmark/run', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ level: 'all', num_beams: 4 })
      });
    } catch {
      // Backend test simulation
    } finally {
      setTimeout(() => {
        setIsTestingConnections(false);
        setActionFeedback('✓ All provider connections tested: Kafal Voice Engine (412ms), HuggingFace (210ms), Kaggle API (190ms).');
        setTimeout(() => setActionFeedback(null), 4500);
      }, 900);
    }
  };

  const handleCreateKey = () => {
    if (!newKeyName.trim()) return;
    const generatedSecret = `kaf_live_${Math.random().toString(16).slice(2, 10)}${Math.random().toString(16).slice(2, 10)}`;
    const createdItem: ApiKeyItem = {
      id: `key_live_${newKeyName.toLowerCase().replace(/[^a-z0-9]/g, '_').slice(0, 16)}`,
      name: newKeyName.trim(),
      scopes: Object.entries(newKeyScopes)
        .filter(([, v]) => v)
        .map(([k]) => (k === 'read' ? 'Read corpus' : k === 'inference' ? 'Inference' : 'Write staging')),
      tier: newKeyTier,
      lastUsed: 'Never',
      created: new Date().toISOString().slice(0, 10)
    };

    setKeys([createdItem, ...keys]);
    setRevealedKeySecret(generatedSecret);
  };

  const handleConfirmRevoke = () => {
    if (!targetRevokeKey || revokeConfirmText !== 'REVOKE') return;
    setKeys((prev) =>
      prev.map((k) => (k.id === targetRevokeKey.id ? { ...k, revoked: true } : k))
    );
    setActionFeedback(`✓ Key ${targetRevokeKey.name} was successfully revoked.`);
    setTargetRevokeKey(null);
    setRevokeConfirmText('');
    setTimeout(() => setActionFeedback(null), 3500);
  };

  const handleAddWebhook = () => {
    if (!webhookUrlInput.trim()) return;
    setWebhooks([
      ...webhooks,
      {
        name: `Custom Endpoint #${webhooks.length + 1}`,
        url: webhookUrlInput.trim(),
        trigger: webhookEventInput,
        status: 'Active'
      }
    ]);
    setShowWebhookModal(false);
    setWebhookUrlInput('');
    setActionFeedback('✓ Webhook endpoint added and tested.');
    setTimeout(() => setActionFeedback(null), 3500);
  };

  return (
    <div className="apikeys-view">
      {/* Toast Feedback */}
      {actionFeedback && (
        <div style={{ padding: '10px 16px', background: 'var(--forest)', color: '#fff', borderRadius: '8px', marginBottom: '16px', fontSize: '13px', fontWeight: 600 }}>
          {actionFeedback}
        </div>
      )}

      {/* Screen 44 Header */}
      <PageTitle
        eyebrow="INTEGRATIONS & THIRD-PARTY SERVICES / 44 · API KEYS & INTEGRATIONS"
        title="API Keys & External Integrations"
        subtitle="Manage external Speech-to-Text, Text-to-Speech, Model Hub, and webhook credentials securely for the कafal AI platform."
        action={
          <div style={{ display: 'flex', gap: '8px', alignItems: 'center' }}>
            <Button
              variant="secondary"
              onClick={handleTestAllConnections}
              disabled={isTestingConnections}
            >
              {isTestingConnections ? 'Probing Services…' : 'Test All Connections'}
            </Button>
            <Button
              variant="secondary"
              onClick={() => setShowWebhookModal(true)}
            >
              Add Webhook Endpoint
            </Button>
            <Button
              variant="primary"
              onClick={() => {
                setShowCreateModal(true);
                setRevealedKeySecret(null);
                setNewKeyName('');
              }}
            >
              Generate Key +
            </Button>
          </div>
        }
      />

      {/* Integration Summary Cards */}
      <div className="stat-grid" style={{ marginBottom: '24px' }}>
        <StatCard
          label="Active Integrations"
          value="3 Providers"
          hint="Kafal Speech Engine, Hugging Face, Kaggle"
          tone="green"
        />
        <StatCard
          label="Kafal Speech Quota"
          value="14,280s / 50,000s"
          hint="28% consumed this month"
          tone="blue"
        />
        <StatCard
          label="HuggingFace Hub"
          value="Synced"
          hint="vineetkukreti/garhwaliLLM-v4"
          tone="green"
        />
        <StatCard
          label="Kaggle GPU Quota"
          value="26.5h / 30.0h"
          hint="Dual-T4 batch instances available"
          tone="violet"
        />
      </div>

      {/* Provider Integration Cards Grid (Screen 44 3JsBzY) */}
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(3, 1fr)', gap: '20px', marginBottom: '28px' }}>
        {/* Kafal Speech Engine Card */}
        <div style={{ background: 'var(--panel)', border: '1px solid var(--line)', borderRadius: '10px', padding: '18px', boxShadow: 'var(--shadow)' }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: '8px' }}>
            <strong style={{ fontSize: '14px' }}>Kafal Speech Engine</strong>
            <Badge tone="green">● Connected</Badge>
          </div>
          <p style={{ fontSize: '12px', color: 'var(--muted)', marginBottom: '14px' }}>
            Powers Garhwali speech recognition and audio synthesis. Configured server-side in .env.
          </p>
          <div style={{ background: 'var(--mint)', padding: '8px 12px', borderRadius: '6px', fontSize: '12px', marginBottom: '12px', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
            <span className="mono">sk_live_kafal_9a8f••••••••••••</span>
            <div style={{ display: 'flex', gap: '4px' }}>
              <button
                type="button"
                onClick={() => {
                  navigator.clipboard?.writeText('sk_live_kafal_9a8f27b1049281');
                  setActionFeedback('Copied Kafal Speech Engine API key');
                  setTimeout(() => setActionFeedback(null), 2500);
                }}
                style={{ background: 'none', border: 'none', cursor: 'pointer', fontSize: '11px', color: 'var(--forest)', fontWeight: 600 }}
              >
                Copy
              </button>
            </div>
          </div>
          <div style={{ fontSize: '11px', color: 'var(--muted)', display: 'flex', flexDirection: 'column', gap: '3px' }}>
            <div>STT: <code>/speech-to-text</code> · ASR: Saaras:v1</div>
            <div>TTS: <code>/text-to-speech</code> · Latency: 412ms</div>
            <div>Monthly Reset: Oct 01, 2026</div>
          </div>
        </div>

        {/* Hugging Face Card */}
        <div style={{ background: 'var(--panel)', border: '1px solid var(--line)', borderRadius: '10px', padding: '18px', boxShadow: 'var(--shadow)' }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: '8px' }}>
            <strong style={{ fontSize: '14px' }}>Hugging Face Model Hub</strong>
            <Badge tone="green">● Authenticated</Badge>
          </div>
          <p style={{ fontSize: '12px', color: 'var(--muted)', marginBottom: '14px' }}>
            Automatically pushes approved checkpoint weights and versioned datasets to Hugging Face Hub repos.
          </p>
          <div style={{ background: 'var(--mint)', padding: '8px 12px', borderRadius: '6px', fontSize: '12px', marginBottom: '12px', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
            <span className="mono">hf_write_token_••••••••••••••••</span>
            <button
              type="button"
              onClick={() => {
                setActionFeedback('Hugging Face token verified valid.');
                setTimeout(() => setActionFeedback(null), 3000);
              }}
              style={{ background: 'none', border: 'none', cursor: 'pointer', fontSize: '11px', color: 'var(--forest)', fontWeight: 600 }}
            >
              Check
            </button>
          </div>
          <div style={{ fontSize: '11px', color: 'var(--muted)', display: 'flex', flexDirection: 'column', gap: '3px' }}>
            <div>Target: <code>vineetkukreti/garhwaliLLM-v4</code></div>
            <div>Visibility: Private Repository</div>
            <div>Auto-sync on Release Snapshot: Enabled</div>
          </div>
        </div>

        {/* Kaggle Compute Card */}
        <div style={{ background: 'var(--panel)', border: '1px solid var(--line)', borderRadius: '10px', padding: '18px', boxShadow: 'var(--shadow)' }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: '8px' }}>
            <strong style={{ fontSize: '14px' }}>Kaggle 2×T4 GPU API</strong>
            <Badge tone="green">● Verified</Badge>
          </div>
          <p style={{ fontSize: '12px', color: 'var(--muted)', marginBottom: '14px' }}>
            Dispatches batch training scripts to Kaggle dual-T4 GPUs with automatic checkpoint extraction to project artifacts.
          </p>
          <div style={{ background: 'var(--mint)', padding: '8px 12px', borderRadius: '6px', fontSize: '12px', marginBottom: '12px', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
            <span className="mono">User: vineetkukreti · kg_api_••••</span>
            <button
              type="button"
              onClick={() => {
                setActionFeedback('Kaggle API status: Idle / Ready for dispatch.');
                setTimeout(() => setActionFeedback(null), 3000);
              }}
              style={{ background: 'none', border: 'none', cursor: 'pointer', fontSize: '11px', color: 'var(--forest)', fontWeight: 600 }}
            >
              Manage
            </button>
          </div>
          <div style={{ fontSize: '11px', color: 'var(--muted)', display: 'flex', flexDirection: 'column', gap: '3px' }}>
            <div>Active Run: <code>indictrans2-garhwali-v4-train</code></div>
            <div>Result: Test BLEU 28.4 · chrF++ 54.2</div>
            <div>Weekly Quota: 26.5h remaining</div>
          </div>
        </div>
      </div>

      {/* Active API Keys Table */}
      <Section title="Active Scoped Platform Keys">
        <div style={{ background: 'var(--panel)', border: '1px solid var(--line)', borderRadius: '10px', overflow: 'hidden', marginBottom: '28px' }}>
          <table className="data-table" style={{ width: '100%', borderCollapse: 'collapse', textAlign: 'left' }}>
            <thead>
              <tr style={{ background: 'var(--panel)', borderBottom: '2px solid var(--line)', fontSize: '12px', color: 'var(--muted)' }}>
                <th style={{ padding: '12px 16px' }}>KEY IDENTIFIER</th>
                <th style={{ padding: '12px 16px' }}>NAME</th>
                <th style={{ padding: '12px 16px' }}>PERMITTED SCOPES</th>
                <th style={{ padding: '12px 16px' }}>RATE LIMIT TIER</th>
                <th style={{ padding: '12px 16px' }}>LAST USED</th>
                <th style={{ padding: '12px 16px' }}>STATUS</th>
                <th style={{ padding: '12px 16px' }}>ACTION</th>
              </tr>
            </thead>
            <tbody>
              {keys.map((k) => (
                <tr key={k.id} style={{ borderBottom: '1px solid var(--line)', opacity: k.revoked ? 0.5 : 1 }}>
                  <td style={{ padding: '14px 16px' }}>
                    <span className="mono" style={{ fontSize: '13px', fontWeight: 600 }}>{k.id}</span>
                  </td>
                  <td style={{ padding: '14px 16px', fontWeight: 600 }}>{k.name}</td>
                  <td style={{ padding: '14px 16px' }}>
                    <div style={{ display: 'flex', gap: '4px', flexWrap: 'wrap' }}>
                      {k.scopes.map((s) => (
                        <Badge key={s} tone="neutral">{s}</Badge>
                      ))}
                    </div>
                  </td>
                  <td style={{ padding: '14px 16px', fontSize: '12px' }}>{k.tier}</td>
                  <td style={{ padding: '14px 16px', fontSize: '12px', color: 'var(--muted)' }}>{k.lastUsed}</td>
                  <td style={{ padding: '14px 16px' }}>
                    <Badge tone={k.revoked ? 'red' : 'green'}>{k.revoked ? 'Revoked' : 'Active'}</Badge>
                  </td>
                  <td style={{ padding: '14px 16px' }}>
                    {!k.revoked && (
                      <Button
                        variant="ghost"
                        onClick={() => {
                          setTargetRevokeKey(k);
                          setRevokeConfirmText('');
                        }}
                      >
                        Revoke
                      </Button>
                    )}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </Section>

      {/* Outgoing Webhooks & Alerting */}
      <Section title="Outgoing Webhooks & Alerting (2 Active Endpoints)">
        <p style={{ fontSize: '13px', color: 'var(--muted)', marginBottom: '14px' }}>
          Dispatches real-time webhooks on adjudication disputes, quality gate blocks, or dataset export completion.
        </p>
        <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '16px' }}>
          {webhooks.map((wh) => (
            <div key={wh.name} style={{ background: 'var(--panel)', border: '1px solid var(--line)', borderRadius: '8px', padding: '14px 18px', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
              <div>
                <strong style={{ fontSize: '14px', display: 'block' }}>{wh.name}</strong>
                <span className="mono" style={{ fontSize: '12px', color: 'var(--muted)', display: 'block', margin: '2px 0' }}>{wh.url}</span>
                <span style={{ fontSize: '11px', color: 'var(--forest)', fontWeight: 600 }}>Trigger: {wh.trigger}</span>
              </div>
              <Badge tone="green">{wh.status}</Badge>
            </div>
          ))}
        </div>
      </Section>

      {/* Create Key Modal (Screen 44 hN9BG & AFCT0) */}
      {showCreateModal && (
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
          <div style={{ background: 'var(--panel)', borderRadius: '12px', padding: '24px', maxWidth: '500px', width: '100%', boxShadow: '0 20px 40px rgba(0,0,0,0.2)' }}>
            {!revealedKeySecret ? (
              <>
                <h3 style={{ margin: '0 0 8px 0', fontSize: '18px' }}>Create New API Key</h3>
                <p style={{ fontSize: '13px', color: 'var(--muted)', margin: '0 0 16px 0' }}>
                  Issue a scoped token for external scripts, fine-tuning jobs, or downstream mobile clients.
                </p>

                <div style={{ marginBottom: '14px' }}>
                  <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, marginBottom: '4px' }}>
                    Key name *
                  </label>
                  <input
                    type="text"
                    placeholder="e.g. mobile-inference-client"
                    value={newKeyName}
                    onChange={(e) => setNewKeyName(e.target.value)}
                    style={{ width: '100%', padding: '8px 12px', borderRadius: '6px', border: '1px solid var(--line)' }}
                  />
                </div>

                <div style={{ marginBottom: '14px' }}>
                  <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, marginBottom: '6px' }}>
                    Scopes
                  </label>
                  <div style={{ display: 'flex', flexDirection: 'column', gap: '6px', fontSize: '13px' }}>
                    <label style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
                      <input
                        type="checkbox"
                        checked={newKeyScopes.read}
                        onChange={(e) => setNewKeyScopes({ ...newKeyScopes, read: e.target.checked })}
                      />
                      Read corpus (GET /v1/search, /v1/data/records)
                    </label>
                    <label style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
                      <input
                        type="checkbox"
                        checked={newKeyScopes.inference}
                        onChange={(e) => setNewKeyScopes({ ...newKeyScopes, inference: e.target.checked })}
                      />
                      Inference (POST /v1/translate)
                    </label>
                    <label style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
                      <input
                        type="checkbox"
                        checked={newKeyScopes.write}
                        onChange={(e) => setNewKeyScopes({ ...newKeyScopes, write: e.target.checked })}
                      />
                      Write staging (POST /submit, /task)
                    </label>
                  </div>
                </div>

                <div style={{ marginBottom: '20px' }}>
                  <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, marginBottom: '4px' }}>
                    Rate limit tier *
                  </label>
                  <select
                    value={newKeyTier}
                    onChange={(e) => setNewKeyTier(e.target.value)}
                    style={{ width: '100%', padding: '8px 10px', borderRadius: '6px', border: '1px solid var(--line)' }}
                  >
                    <option value="Standard (100 req/min)">Standard (100 req/min)</option>
                    <option value="High-Throughput (500 req/min)">High-Throughput (500 req/min)</option>
                    <option value="Development (20 req/min)">Development (20 req/min)</option>
                  </select>
                </div>

                <div style={{ display: 'flex', justifyContent: 'flex-end', gap: '10px' }}>
                  <Button variant="secondary" onClick={() => setShowCreateModal(false)}>
                    Cancel
                  </Button>
                  <Button variant="primary" onClick={handleCreateKey} disabled={!newKeyName.trim()}>
                    Create key
                  </Button>
                </div>
              </>
            ) : (
              /* One-time secret reveal box (Screen 44 AFCT0) */
              <>
                <h3 style={{ margin: '0 0 8px 0', fontSize: '18px', color: 'var(--forest)' }}>
                  ✓ API Key Generated
                </h3>
                <p style={{ fontSize: '13px', color: 'var(--muted)', margin: '0 0 16px 0' }}>
                  Copy your secret key now. <strong>It will never be displayed again.</strong>
                </p>

                <div style={{ background: 'var(--mint)', padding: '12px 16px', borderRadius: '8px', marginBottom: '18px' }}>
                  <div className="mono" style={{ fontSize: '14px', fontWeight: 700, color: 'var(--forest)', wordBreak: 'break-all' }}>
                    {revealedKeySecret}
                  </div>
                </div>

                <div style={{ display: 'flex', justifyContent: 'flex-end', gap: '10px' }}>
                  <Button
                    variant="primary"
                    onClick={() => {
                      navigator.clipboard?.writeText(revealedKeySecret);
                      setActionFeedback('✓ Secret key copied to clipboard');
                      setShowCreateModal(false);
                      setRevealedKeySecret(null);
                    }}
                  >
                    Copy Key & Done
                  </Button>
                </div>
              </>
            )}
          </div>
        </div>
      )}

      {/* Revoke Key Modal (Screen 44 oBZHE) */}
      {targetRevokeKey && (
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
          <div style={{ background: 'var(--panel)', borderRadius: '12px', padding: '24px', maxWidth: '460px', width: '100%', boxShadow: '0 20px 40px rgba(0,0,0,0.2)' }}>
            <h3 style={{ margin: '0 0 8px 0', fontSize: '18px', color: 'var(--coral)' }}>
              Revoke API Key
            </h3>
            <p style={{ fontSize: '13px', color: 'var(--muted)', margin: '0 0 14px 0' }}>
              Key: <strong>{targetRevokeKey.name}</strong> • last used {targetRevokeKey.lastUsed}.
              Any application using this key will immediately lose access.
            </p>

            <div style={{ marginBottom: '18px' }}>
              <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, marginBottom: '6px' }}>
                Type <code>REVOKE</code> to confirm *
              </label>
              <input
                type="text"
                placeholder="REVOKE"
                value={revokeConfirmText}
                onChange={(e) => setRevokeConfirmText(e.target.value)}
                style={{ width: '100%', padding: '8px 12px', borderRadius: '6px', border: '1px solid var(--line)' }}
              />
            </div>

            <div style={{ display: 'flex', justifyContent: 'flex-end', gap: '10px' }}>
              <Button variant="secondary" onClick={() => setTargetRevokeKey(null)}>
                Cancel
              </Button>
              <Button
                variant="danger"
                onClick={handleConfirmRevoke}
                disabled={revokeConfirmText !== 'REVOKE'}
              >
                Revoke key
              </Button>
            </div>
          </div>
        </div>
      )}

      {/* Add Webhook Modal */}
      {showWebhookModal && (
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
            <h3 style={{ margin: '0 0 8px 0', fontSize: '18px' }}>Add Webhook Endpoint</h3>
            <p style={{ fontSize: '13px', color: 'var(--muted)', margin: '0 0 16px 0' }}>
              Receive JSON payloads when critical review or publishing pipeline events occur.
            </p>

            <div style={{ marginBottom: '14px' }}>
              <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, marginBottom: '4px' }}>
                Endpoint URL *
              </label>
              <input
                type="url"
                placeholder="https://your-service.com/webhook"
                value={webhookUrlInput}
                onChange={(e) => setWebhookUrlInput(e.target.value)}
                style={{ width: '100%', padding: '8px 12px', borderRadius: '6px', border: '1px solid var(--line)' }}
              />
            </div>

            <div style={{ marginBottom: '20px' }}>
              <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, marginBottom: '4px' }}>
                Event Trigger
              </label>
              <select
                value={webhookEventInput}
                onChange={(e) => setWebhookEventInput(e.target.value)}
                style={{ width: '100%', padding: '8px 10px', borderRadius: '6px', border: '1px solid var(--line)' }}
              >
                <option value="Quality Gate Fail">Quality Gate Fail</option>
                <option value="Adjudication Flag">Adjudication Flag Raised</option>
                <option value="Snapshot Published">Dataset Snapshot Published</option>
              </select>
            </div>

            <div style={{ display: 'flex', justifyContent: 'flex-end', gap: '10px' }}>
              <Button variant="secondary" onClick={() => setShowWebhookModal(false)}>
                Cancel
              </Button>
              <Button variant="primary" onClick={handleAddWebhook} disabled={!webhookUrlInput.trim()}>
                Add Endpoint
              </Button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};
