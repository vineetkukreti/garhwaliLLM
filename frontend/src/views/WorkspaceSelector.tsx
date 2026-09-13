import React, { useState } from 'react';
import { Route } from '../types';
import { checkRouteAccess, getCurrentUser } from '../auth/authService';

interface WorkspaceSelectorProps {
  onNavigate: (route: Route) => void;
}

export const WorkspaceSelector: React.FC<WorkspaceSelectorProps> = ({ onNavigate }) => {
  const [searchQuery, setSearchQuery] = useState('');
  const [showCreateModal, setShowCreateModal] = useState(false);
  const [newProjectName, setNewProjectName] = useState('');
  const [newProjectDialect, setNewProjectDialect] = useState('Srinagariya');
  const [feedbackMsg, setFeedbackMsg] = useState('');

  const projects = [
    {
      id: 'ws-core-v4',
      name: 'Garhwali MT Core (v4.0 Production)',
      tag: 'Production Standard',
      tagColor: '#10b981',
      dialect: 'Srinagariya (Central Standard · Chatak 1959)',
      dataset: '8,642 verified sentence pairs',
      metrics: 'chrF++ 91.7 / BLEU 38.4',
      status: 'Live Serving',
      queue: '8 pending reviews',
      lead: 'Vineet Kukreti',
      targetRoute: 'dashboard' as Route
    },
    {
      id: 'ws-pilot-tehri',
      name: 'Native Review Pilot (Tehri & Chamoli)',
      tag: 'Active Campaign',
      tagColor: '#f59e0b',
      dialect: 'Tehriyali & Chamoli regional dialects',
      dataset: '2,400 field sentence pairs',
      metrics: 'Double-blind consensus pass in progress',
      status: 'Reviewing',
      queue: '42 pending reviews',
      lead: 'Anita Sharma',
      targetRoute: 'queue' as Route
    },
    {
      id: 'ws-oral-jagar',
      name: 'Elder Oral STT & Jagar Archive',
      tag: 'Audio & Oral Heritage',
      tagColor: '#8b5cf6',
      dialect: 'Salani & Border valley dialects',
      dataset: '40 hours oral master audio (.wav 16kHz)',
      metrics: '78 transcriptions aligned to Devanagari',
      status: 'Oral Curation',
      queue: '12 audio segments awaiting native listen',
      lead: 'Dr. Rajeshwar Semwal',
      targetRoute: 'voice' as Route
    },
    {
      id: 'ws-hidden-bench',
      name: 'Hidden Linguistic Benchmark (Diagnostic)',
      tag: 'Evaluation Suite',
      tagColor: '#3b82f6',
      dialect: 'Multi-Dialect 6-Level Probe Challenge',
      dataset: '520 held-out sentence pairs',
      metrics: '27 Chatak grammar rules / zero leakage',
      status: 'Locked / Held-Out',
      queue: 'Automated runner ready',
      lead: 'Vineet Kukreti',
      targetRoute: 'benchmark' as Route
    }
  ];

  const account = getCurrentUser();
  const filteredProjects = projects.filter(p => checkRouteAccess(p.targetRoute, account.role).allowed).filter(p =>
    p.name.toLowerCase().includes(searchQuery.toLowerCase()) ||
    p.dialect.toLowerCase().includes(searchQuery.toLowerCase()) ||
    p.lead.toLowerCase().includes(searchQuery.toLowerCase())
  );

  const handleCreateProject = (e: React.FormEvent) => {
    e.preventDefault();
    if (!newProjectName.trim()) return;
    setFeedbackMsg(`Project "${newProjectName}" created successfully. Initialized in staging.`);
    setShowCreateModal(false);
    setNewProjectName('');
    setTimeout(() => setFeedbackMsg(''), 4000);
  };

  return (
    <div className="view-container animate-fade-in" style={{ padding: '24px 32px', maxWidth: '1440px', margin: '0 auto' }}>
      {/* Header */}
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: '28px', borderBottom: '1px solid var(--border)', paddingBottom: '24px' }}>
        <div>
          <div style={{
            display: 'inline-flex',
            alignItems: 'center',
            gap: '8px',
            padding: '4px 12px',
            borderRadius: '999px',
            background: 'rgba(59, 130, 246, 0.1)',
            color: '#3b82f6',
            fontSize: '12px',
            fontWeight: 600,
            textTransform: 'uppercase',
            letterSpacing: '0.05em',
            marginBottom: '8px'
          }}>
            <span>❖</span> SCREEN 04 · WORKSPACE SELECTOR
          </div>
          <h1 style={{ fontSize: '26px', fontWeight: 800, color: 'var(--text-main)', margin: '0 0 6px 0' }}>
            Multi-Tenant Workspace & Project Selector
          </h1>
          <p style={{ fontSize: '14px', color: 'var(--text-muted)', margin: 0 }}>
            Switch between production translation models, regional field campaigns, and diagnostic benchmarks.
          </p>
        </div>
        {account.role === 'admin' && <button
          onClick={() => setShowCreateModal(true)}
          className="btn btn-primary"
          style={{ display: 'flex', alignItems: 'center', gap: '8px', padding: '10px 20px', fontWeight: 600 }}
        >
          <span>+</span> Create New Project
        </button>}
      </div>

      {feedbackMsg && (
        <div style={{ background: 'rgba(16, 185, 129, 0.15)', border: '1px solid #10b981', color: '#10b981', padding: '12px 16px', borderRadius: '8px', marginBottom: '24px', fontSize: '14px' }}>
          ✓ {feedbackMsg}
        </div>
      )}

      {/* Search Filter */}
      <div style={{ marginBottom: '24px' }}>
        <input
          type="text"
          placeholder="Search projects by name, dialect, or researcher..."
          value={searchQuery}
          onChange={(e) => setSearchQuery(e.target.value)}
          style={{
            width: '100%',
            maxWidth: '480px',
            padding: '10px 16px',
            borderRadius: '8px',
            border: '1px solid var(--border)',
            background: 'var(--bg-card)',
            color: 'var(--text-main)',
            fontSize: '14px'
          }}
        />
      </div>

      {/* Grid of Workspaces */}
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(380px, 1fr))', gap: '20px' }}>
        {filteredProjects.map((p) => (
          <div key={p.id} className="card" style={{ padding: '24px', display: 'flex', flexDirection: 'column', border: '1px solid var(--border)', borderRadius: '12px' }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '14px' }}>
              <span style={{
                fontSize: '11px',
                fontWeight: 700,
                background: `${p.tagColor}1A`,
                color: p.tagColor,
                padding: '3px 10px',
                borderRadius: '6px'
              }}>
                {p.tag}
              </span>
              <span style={{ fontSize: '12px', color: 'var(--text-muted)' }}>Lead: <strong>{p.lead}</strong></span>
            </div>

            <h3 style={{ fontSize: '18px', fontWeight: 700, margin: '0 0 10px 0', color: 'var(--text-main)' }}>
              {p.name}
            </h3>

            <div style={{ fontSize: '13px', color: 'var(--text-muted)', display: 'flex', flexDirection: 'column', gap: '6px', marginBottom: '20px', flexGrow: 1 }}>
              <div><strong>Dialect:</strong> {p.dialect}</div>
              <div><strong>Corpus Size:</strong> {p.dataset}</div>
              <div><strong>Health / Status:</strong> {p.metrics}</div>
              <div><strong>Active Queue:</strong> <span style={{ color: p.tagColor, fontWeight: 600 }}>{p.queue}</span></div>
            </div>

            <button
              onClick={() => onNavigate(p.targetRoute)}
              className="btn btn-secondary"
              style={{ width: '100%', justifyContent: 'center', fontWeight: 600, padding: '10px 0' }}
            >
              Open Workspace →
            </button>
          </div>
        ))}
      </div>

      {/* Create Project Modal */}
      {showCreateModal && (
        <div style={{
          position: 'fixed',
          inset: 0,
          background: 'rgba(0,0,0,0.5)',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          zIndex: 1000,
          padding: '20px'
        }}>
          <div className="card" style={{ width: '100%', maxWidth: '500px', padding: '28px', borderRadius: '12px', background: 'var(--bg-card)' }}>
            <h2 style={{ fontSize: '20px', fontWeight: 700, margin: '0 0 8px 0', color: 'var(--text-main)' }}>Create New Project Workspace</h2>
            <p style={{ fontSize: '13px', color: 'var(--text-muted)', margin: '0 0 20px 0' }}>
              Initialize an isolated dataset repository with dedicated role quotas and dialect models.
            </p>
            <form onSubmit={handleCreateProject}>
              <div style={{ marginBottom: '16px' }}>
                <label style={{ display: 'block', fontSize: '13px', fontWeight: 600, marginBottom: '6px', color: 'var(--text-main)' }}>
                  Project Name *
                </label>
                <input
                  type="text"
                  required
                  placeholder="e.g. Rawain Dialect Folklore Project"
                  value={newProjectName}
                  onChange={(e) => setNewProjectName(e.target.value)}
                  style={{ width: '100%', padding: '10px 14px', borderRadius: '6px', border: '1px solid var(--border)', background: 'var(--bg-subtle)', color: 'var(--text-main)', fontSize: '14px' }}
                />
              </div>
              <div style={{ marginBottom: '24px' }}>
                <label style={{ display: 'block', fontSize: '13px', fontWeight: 600, marginBottom: '6px', color: 'var(--text-main)' }}>
                  Primary Target Dialect *
                </label>
                <select
                  value={newProjectDialect}
                  onChange={(e) => setNewProjectDialect(e.target.value)}
                  style={{ width: '100%', padding: '10px 14px', borderRadius: '6px', border: '1px solid var(--border)', background: 'var(--bg-subtle)', color: 'var(--text-main)', fontSize: '14px' }}
                >
                  <option value="Srinagariya">Srinagariya (Standard Literary · Pauri)</option>
                  <option value="Tehriyali">Tehriyali (Western Bhagirathi Basin)</option>
                  <option value="Chamoli">Chamoli (Alaknanda Higher Valley)</option>
                  <option value="Salani">Salani (Southern Foothills)</option>
                  <option value="Rawalti">Rawalti / Jaunpuri (Western Transitional)</option>
                </select>
              </div>
              <div style={{ display: 'flex', justifyContent: 'flex-end', gap: '12px' }}>
                <button
                  type="button"
                  onClick={() => setShowCreateModal(false)}
                  className="btn btn-secondary"
                  style={{ padding: '8px 16px' }}
                >
                  Cancel
                </button>
                <button
                  type="submit"
                  className="btn btn-primary"
                  style={{ padding: '8px 20px' }}
                >
                  Initialize Workspace
                </button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  );
};
