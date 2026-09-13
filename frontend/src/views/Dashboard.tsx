import React, { useEffect, useState } from 'react';
import { Route, SpeechStatus } from '../types';
import { fetchBootstrapData, getSpeechStatus, fetchAuditEvents } from '../services/api';
import { getCurrentUser } from '../auth/authService';

type Metrics = { queue_count: number; adjudication_count: number; verified_gold_count: number; total_items: number };
export const Dashboard: React.FC<{ onNavigate: (route: Route) => void }> = ({ onNavigate }) => {
  const [metrics, setMetrics] = useState<Metrics | null>(null);
  const [speech, setSpeech] = useState<SpeechStatus | null>(null);
  const [activity, setActivity] = useState<{ actor?: string; action?: string; created_at?: string }[] | null>(null);
  const [loading, setLoading] = useState(true);
  const load = async () => {
    setLoading(true);
    const result = await fetchBootstrapData();
    setMetrics(result?.dashboard ?? null);
    setLoading(false);
  };
  useEffect(() => {
    void load();
    void getSpeechStatus().then(setSpeech).catch(() => setSpeech(null));
    void fetchAuditEvents({ limit: 4 }).then(result => {
      const records = result?.records ?? result?.items;
      setActivity(records ? records.map(event => ({
        actor: typeof event.actor === 'string' ? event.actor : event.actor?.name || event.actor?.id || 'Workspace member',
        action: String(event.action || 'Workspace event'),
        created_at: event.occurred_at
      })) : null);
    });
  }, []);
  const number = (value?: number) => value === undefined ? (loading ? '…' : '—') : value.toLocaleString();
  const user = getCurrentUser();
  const stages: [string, number | undefined, string][] = [
    ['Candidate / in review', metrics?.queue_count, 'Import or annotate to add more'],
    ['Awaiting adjudication', metrics?.adjudication_count, 'Conflicting independent decisions'],
    ['Gold status in the corpus', metrics?.verified_gold_count, 'Release requires review and rights evidence'],
    ['All records', metrics?.total_items, 'Current workspace']
  ];
  return <div className="pen-dashboard">
    <div className="pen-dashboard-title"><div>
      <p className="eyebrow">{new Date().toLocaleDateString('en-GB', { weekday: 'long', day: 'numeric', month: 'long', year: 'numeric' })}</p>
      <h1>Good {new Date().getHours() < 12 ? 'morning' : 'evening'}, {user.name.split(' ')[0]} — 3 things need you today</h1>
    </div><button className="pen-workspace-action" onClick={() => onNavigate('queue')}>Start reviewing →</button></div>
    <p className="pen-dashboard-purpose">What this screen is for: your personal to-do list across the whole lifecycle. Work top to bottom — review the queue, resolve conflicts and check the model.</p>
    {!loading && !metrics && <p role="alert">Workspace data is unavailable. <button onClick={() => void load()}>Retry</button></p>}
    <div className="pen-today-tasks">
      <article><span className="pen-task-label">2 · REVIEW</span><div><strong>{number(metrics?.queue_count)}</strong> records waiting in your queue</div><p>Candidate records need independent review</p><button onClick={() => onNavigate('queue')}>Open queue →</button></article>
      <article><span className="pen-task-label">3 · VERIFY</span><div><strong>{number(metrics?.adjudication_count)}</strong> conflicts need your ruling</div><p>Resolve disagreements between reviewers</p><button onClick={() => onNavigate('adjudication')}>Adjudicate →</button></article>
      <article><span className="pen-task-label">5 · TEST</span><div><strong>{speech?.model_version || 'v4'}</strong> {speech?.model_loaded ? 'is loaded — check diagnostics' : 'model status unavailable'}</div><p>Run the 6-tier suite before sharing the checkpoint</p><button onClick={() => onNavigate('benchmark')}>Run tester →</button></article>
    </div>
    <div className="pen-dashboard-lower">
      <section><h2>Where the data is right now</h2><p>Current workspace counts. Candidate and machine-reviewed data still require independent review.</p>
        {stages.map(([label, value, hint]) => <div className="pen-pipeline-stage" key={label}><div><span>{label}</span><span>{number(value)}</span></div><progress aria-label={label} value={value ?? 0} max={Math.max(1, metrics?.total_items ?? 1)} /><small>{hint}</small></div>)}
      </section>
      <section><h2>What your team did</h2>
        {activity?.length ? activity.map((event, i) => <div className="pen-team-event" key={i}><span className="pen-team-avatar">{(event.actor || '?').slice(0, 2).toUpperCase()}</span><div><strong>{event.actor || 'Workspace member'}</strong><p>{event.action || 'Workspace event'}</p></div></div>) : <p>{loading ? 'Loading activity…' : activity ? 'No recent activity.' : 'Team activity is unavailable.'}</p>}
      </section>
    </div>
  </div>;
};
