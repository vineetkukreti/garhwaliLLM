import React, { useState } from 'react';
import { PageTitle } from '../components/common/PageTitle';
import { Section } from '../components/common/Section';
import { Badge } from '../components/common/Badge';
import { Button } from '../components/common/Button';

type Key = {
  id: string;
  label: string;
  scope: 'read' | 'translate' | 'admin';
  created: string;
  lastUsed: string;
  revoked?: boolean;
};

const INITIAL: Key[] = [
  { id: 'kaf_live_7f2a…d19c', label: 'Research notebook (Kaggle)', scope: 'translate', created: '2026-08-02', lastUsed: '2026-09-11' },
  { id: 'kaf_live_1b88…4ae0', label: 'Corpus dashboard (read-only)', scope: 'read', created: '2026-07-19', lastUsed: '2026-09-09' },
  { id: 'kaf_live_c410…9d33', label: 'Deprecated CI runner', scope: 'admin', created: '2026-06-04', lastUsed: '2026-07-30', revoked: true }
];

const INTEGRATIONS = [
  { name: 'Sarvam AI', purpose: 'Speech-to-text (saaras) and text-to-speech (Bulbul v3)', env: 'SARVAM_API_KEY', tone: 'green' as const },
  { name: 'Hugging Face Hub', purpose: 'Checkpoint and dataset publishing (@vineetkukreti)', env: 'HF_TOKEN', tone: 'green' as const },
  { name: 'Kaggle', purpose: 'Dual-T4 training runs and recipe bundles', env: 'KAGGLE_KEY', tone: 'amber' as const }
];

export const ApiKeys: React.FC = () => {
  const [keys, setKeys] = useState<Key[]>(INITIAL);
  const [label, setLabel] = useState('');
  const [scope, setScope] = useState<Key['scope']>('translate');
  const [issued, setIssued] = useState('');

  const create = () => {
    if (!label.trim()) return;
    const secret = `kaf_live_${Math.random().toString(16).slice(2, 10)}${Math.random().toString(16).slice(2, 10)}`;
    setKeys((prev) => [
      { id: `${secret.slice(0, 13)}…${secret.slice(-4)}`, label: label.trim(), scope, created: new Date().toISOString().slice(0, 10), lastUsed: 'never' },
      ...prev
    ]);
    setIssued(secret);
    setLabel('');
  };

  const revoke = (id: string) =>
    setKeys((prev) => prev.map((k) => (k.id === id ? { ...k, revoked: true } : k)));

  return (
    <div className="apikeys-view">
      <PageTitle
        eyebrow="ADMIN / 44 · API KEYS & INTEGRATIONS"
        title="API Keys & Integrations"
        subtitle="Issue scoped keys for the translation API and review which external services this deployment depends on."
        purpose="Keys created here are workspace-local demo credentials; production secrets live in the backend environment, never in the browser."
      />

      <Section
        title="Issue a New Key"
        action={<Badge tone="amber">Shown once — copy it now</Badge>}
      >
        <div className="key-form">
          <input
            placeholder="Key label (e.g. dialect survey notebook)"
            value={label}
            onChange={(e) => setLabel(e.target.value)}
          />
          <select value={scope} onChange={(e) => setScope(e.target.value as Key['scope'])}>
            <option value="read">read — corpus & benchmarks</option>
            <option value="translate">translate — inference endpoints</option>
            <option value="admin">admin — import & release</option>
          </select>
          <Button onClick={create} disabled={!label.trim()}>Create Key</Button>
        </div>
        {issued && (
          <div className="key-issued">
            <span className="mono">{issued}</span>
            <Button variant="secondary" onClick={() => navigator.clipboard?.writeText(issued)}>Copy</Button>
          </div>
        )}
      </Section>

      <Section title="Active Keys">
        <table className="data-table">
          <thead>
            <tr><th>Key</th><th>Label</th><th>Scope</th><th>Created</th><th>Last used</th><th /></tr>
          </thead>
          <tbody>
            {keys.map((k) => (
              <tr key={k.id} className={k.revoked ? 'row-muted' : ''}>
                <td className="mono">{k.id}</td>
                <td>{k.label}</td>
                <td><Badge tone={k.scope === 'admin' ? 'red' : k.scope === 'translate' ? 'blue' : 'neutral'}>{k.scope}</Badge></td>
                <td>{k.created}</td>
                <td>{k.lastUsed}</td>
                <td>
                  {k.revoked ? (
                    <Badge tone="red">Revoked</Badge>
                  ) : (
                    <Button variant="ghost" onClick={() => revoke(k.id)}>Revoke</Button>
                  )}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </Section>

      <Section title="External Integrations">
        <div className="integration-grid">
          {INTEGRATIONS.map((i) => (
            <article key={i.name} className="integration-card">
              <div className="integration-head">
                <strong>{i.name}</strong>
                <Badge tone={i.tone}>{i.tone === 'green' ? 'Configured' : 'Optional'}</Badge>
              </div>
              <p>{i.purpose}</p>
              <span className="mono">{i.env}</span>
            </article>
          ))}
        </div>
      </Section>
    </div>
  );
};
