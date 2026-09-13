import React, { useState, useEffect } from 'react';
import { PageTitle } from '../components/common/PageTitle';
import { Section } from '../components/common/Section';
import { Button } from '../components/common/Button';
import { Badge } from '../components/common/Badge';
import { StatCard } from '../components/common/StatCard';
import { Drawer } from '../components/common/Drawer';
import { fetchPlatformUsers } from '../services/api';

interface PlatformUser {
  id: string;
  name: string;
  email: string;
  role: string;
  languageCred: string;
  assignedQueue: string;
  lastActive: string;
  status: 'ACTIVE' | 'PENDING' | 'LOCKED';
  color: string;
  mfaEnabled: boolean;
  joined: string;
  reviewerId: string;
  agreement: string;
  corrections: string;
  medianTime: string;
  permissions: {
    viewCandidate: boolean;
    readStaged: boolean;
    editTranslations: boolean;
    blindReview: boolean;
    promoteGold: boolean;
    manageKeys: boolean;
  };
}

const DEFAULT_USERS: PlatformUser[] = [
  {
    id: 'usr-001',
    name: 'Anjali Rawat',
    email: 'anjali@example.org',
    role: 'Reviewer',
    languageCred: 'Garhwali native · Hindi C2',
    assignedQueue: '12 assigned',
    lastActive: '11 Sep · 09:42 IST',
    status: 'ACTIVE',
    color: 'coral',
    mfaEnabled: true,
    joined: '12 Aug 2026',
    reviewerId: 'REV-0018',
    agreement: '94.2%',
    corrections: '18 corrections',
    medianTime: '4m 12s',
    permissions: {
      viewCandidate: true,
      readStaged: true,
      editTranslations: true,
      blindReview: true,
      promoteGold: false,
      manageKeys: false
    }
  },
  {
    id: 'usr-002',
    name: 'Vineet Kukreti',
    email: 'vineet@kafal.ai',
    role: 'Project Owner',
    languageCred: 'Native Garhwali · Lead Researcher',
    assignedQueue: '—',
    lastActive: 'Just now',
    status: 'ACTIVE',
    color: 'violet',
    mfaEnabled: true,
    joined: '01 May 2026',
    reviewerId: 'ADMIN-0001',
    agreement: '98.5%',
    corrections: '0',
    medianTime: '1m 20s',
    permissions: {
      viewCandidate: true,
      readStaged: true,
      editTranslations: true,
      blindReview: true,
      promoteGold: true,
      manageKeys: true
    }
  },
  {
    id: 'usr-003',
    name: 'Anita Sharma',
    email: 'anita@example.org',
    role: 'Reviewer',
    languageCred: 'Garhwali native · Srinagariya specialist',
    assignedQueue: '24 assigned',
    lastActive: '12 min ago',
    status: 'ACTIVE',
    color: 'coral',
    mfaEnabled: true,
    joined: '15 Jun 2026',
    reviewerId: 'REV-0004',
    agreement: '89.1%',
    corrections: '42 corrections',
    medianTime: '3m 45s',
    permissions: {
      viewCandidate: true,
      readStaged: true,
      editTranslations: true,
      blindReview: true,
      promoteGold: false,
      manageKeys: false
    }
  },
  {
    id: 'usr-004',
    name: 'Rakesh Kandari',
    email: 'rakesh@example.org',
    role: 'Reviewer',
    languageCred: 'Salani native dialect',
    assignedQueue: '18 assigned',
    lastActive: '41 min ago',
    status: 'ACTIVE',
    color: 'blue',
    mfaEnabled: false,
    joined: '20 Jul 2026',
    reviewerId: 'REV-0012',
    agreement: '84.6%',
    corrections: '29 corrections',
    medianTime: '5m 10s',
    permissions: {
      viewCandidate: true,
      readStaged: true,
      editTranslations: true,
      blindReview: true,
      promoteGold: false,
      manageKeys: false
    }
  },
  {
    id: 'usr-005',
    name: 'Mohan Joshi',
    email: 'mohan.j@example.org',
    role: 'Annotator',
    languageCred: 'Tehri dialect speaker',
    assignedQueue: '45 assigned',
    lastActive: '10 Sep · 19:12 IST',
    status: 'LOCKED',
    color: 'teal',
    mfaEnabled: false,
    joined: '05 Aug 2026',
    reviewerId: 'ANN-0033',
    agreement: '76.2%',
    corrections: '51 corrections',
    medianTime: '6m 20s',
    permissions: {
      viewCandidate: true,
      readStaged: false,
      editTranslations: false,
      blindReview: false,
      promoteGold: false,
      manageKeys: false
    }
  }
];

export const UserManagement: React.FC = () => {
  const [users, setUsers] = useState<PlatformUser[]>(DEFAULT_USERS);
  const [searchQuery, setSearchQuery] = useState('');
  const [roleFilter, setRoleFilter] = useState('all');
  const [statusFilter, setStatusFilter] = useState('all');

  // Selected User Detail (Screen 31 BY1P4)
  const [selectedUser, setSelectedUser] = useState<PlatformUser | null>(null);

  // Invite Modal State (Screen 30 UybRb)
  const [showInviteModal, setShowInviteModal] = useState(false);
  const [inviteEmail, setInviteEmail] = useState('');
  const [inviteRole, setInviteRole] = useState('Reviewer');
  const [inviteDialect, setInviteDialect] = useState('Srinagariya native');
  const [inviteQuota, setInviteQuota] = useState('35 pairs/day');
  const [actionNotice, setActionNotice] = useState<string | null>(null);

  useEffect(() => {
    fetchPlatformUsers().then((res) => {
      if (res && res.length > 0) {
        // Enrich from backend if available
      }
    });
  }, []);

  const filteredUsers = users.filter((u) => {
    if (roleFilter !== 'all' && u.role.toLowerCase() !== roleFilter.toLowerCase()) return false;
    if (statusFilter !== 'all' && u.status !== statusFilter) return false;
    if (searchQuery.trim()) {
      const q = searchQuery.toLowerCase();
      return u.name.toLowerCase().includes(q) || u.email.toLowerCase().includes(q);
    }
    return true;
  });

  const handleSendInvite = () => {
    if (!inviteEmail.trim()) return;
    const newUser: PlatformUser = {
      id: `usr-${Date.now()}`,
      name: inviteEmail.split('@')[0],
      email: inviteEmail.trim(),
      role: inviteRole,
      languageCred: inviteDialect,
      assignedQueue: '0 assigned',
      lastActive: 'Invitation Pending',
      status: 'PENDING',
      color: 'teal',
      mfaEnabled: false,
      joined: new Date().toLocaleDateString(),
      reviewerId: `INV-${Math.floor(1000 + Math.random() * 9000)}`,
      agreement: '—',
      corrections: '0',
      medianTime: '—',
      permissions: {
        viewCandidate: true,
        readStaged: false,
        editTranslations: inviteRole === 'Reviewer',
        blindReview: inviteRole === 'Reviewer',
        promoteGold: false,
        manageKeys: false
      }
    };

    setUsers([...users, newUser]);
    setShowInviteModal(false);
    setInviteEmail('');
    setActionNotice(`✓ Invitation sent to ${inviteEmail}. Pending acceptance.`);
    setTimeout(() => setActionNotice(null), 4000);
  };

  const handleResetMFA = (user: PlatformUser) => {
    setActionNotice(`✓ MFA reset link dispatched to ${user.email}.`);
    setTimeout(() => setActionNotice(null), 4000);
  };

  const handleToggleStatus = (user: PlatformUser) => {
    const nextStatus = user.status === 'LOCKED' ? 'ACTIVE' : 'LOCKED';
    setUsers((prev) =>
      prev.map((u) => (u.id === user.id ? { ...u, status: nextStatus } : u))
    );
    if (selectedUser && selectedUser.id === user.id) {
      setSelectedUser({ ...selectedUser, status: nextStatus });
    }
    setActionNotice(`Account ${user.name} is now ${nextStatus}.`);
    setTimeout(() => setActionNotice(null), 3000);
  };

  const handleSaveUserChanges = () => {
    if (!selectedUser) return;
    setUsers((prev) =>
      prev.map((u) => (u.id === selectedUser.id ? selectedUser : u))
    );
    setActionNotice(`✓ Changes saved for ${selectedUser.name}.`);
    setTimeout(() => setActionNotice(null), 3000);
  };

  return (
    <div className="users-management-view">
      {/* Toast Feedback */}
      {actionNotice && (
        <div style={{ padding: '10px 16px', background: 'var(--forest)', color: '#fff', borderRadius: '8px', marginBottom: '16px', fontSize: '13px', fontWeight: 600 }}>
          {actionNotice}
        </div>
      )}

      {/* Screen 30 Header */}
      <PageTitle
        eyebrow="ADMIN & PERMISSIONS / 30 · USERS & INVITATIONS"
        title="Users & access"
        subtitle="Invite collaborators, assign least-privilege roles and monitor account security."
        action={
          <div style={{ display: 'flex', gap: '8px' }}>
            <Button variant="secondary" onClick={() => setActionNotice('User export downloaded')}>
              Export
            </Button>
            <Button variant="primary" onClick={() => setShowInviteModal(true)}>
              Invite user +
            </Button>
          </div>
        }
      />

      {/* Stat Cards Grid (Screen 30 LoXLn) */}
      <div className="stat-grid" style={{ marginBottom: '24px' }}>
        <StatCard
          label="Active users"
          value="28"
          hint="23 active this month"
          tone="green"
        />
        <StatCard
          label="Pending invites"
          value="4"
          hint="2 expire soon"
          tone="amber"
        />
        <StatCard
          label="Locked accounts"
          value="1"
          hint="Security review (Mohan)"
          tone="red"
        />
        <StatCard
          label="Seats available"
          value="12"
          hint="40 total license seats"
          tone="blue"
        />
      </div>

      {/* Filter Bar */}
      <div
        style={{
          background: 'var(--panel)',
          border: '1px solid var(--line)',
          borderRadius: '10px',
          padding: '12px 18px',
          marginBottom: '20px',
          display: 'flex',
          gap: '12px',
          flexWrap: 'wrap',
          alignItems: 'center',
          boxShadow: 'var(--shadow)'
        }}
      >
        <input
          type="text"
          placeholder="⌕ Search name or email…"
          value={searchQuery}
          onChange={(e) => setSearchQuery(e.target.value)}
          style={{ flex: 2, minWidth: '220px', padding: '8px 12px', borderRadius: '6px', border: '1px solid var(--line)', fontSize: '13px' }}
        />
        <select
          value={roleFilter}
          onChange={(e) => setRoleFilter(e.target.value)}
          style={{ padding: '8px 12px', borderRadius: '6px', border: '1px solid var(--line)', fontSize: '13px' }}
        >
          <option value="all">Role: All Roles</option>
          <option value="reviewer">Reviewer</option>
          <option value="project owner">Project Owner</option>
          <option value="annotator">Annotator</option>
        </select>
        <select
          value={statusFilter}
          onChange={(e) => setStatusFilter(e.target.value)}
          style={{ padding: '8px 12px', borderRadius: '6px', border: '1px solid var(--line)', fontSize: '13px' }}
        >
          <option value="all">Status: All Statuses</option>
          <option value="ACTIVE">Active</option>
          <option value="PENDING">Pending</option>
          <option value="LOCKED">Locked</option>
        </select>
        <select
          defaultValue="garhwali_mt"
          style={{ padding: '8px 12px', borderRadius: '6px', border: '1px solid var(--line)', fontSize: '13px' }}
        >
          <option value="garhwali_mt">Workspace: Garhwali MT</option>
        </select>
      </div>

      {/* Users Table (Screen 30 LoXLn) */}
      <Section title="Workspace Collaborators">
        <div style={{ background: 'var(--panel)', border: '1px solid var(--line)', borderRadius: '10px', overflow: 'hidden' }}>
          <table className="data-table" style={{ width: '100%', borderCollapse: 'collapse', textAlign: 'left' }}>
            <thead>
              <tr style={{ background: 'var(--panel)', borderBottom: '2px solid var(--line)', fontSize: '12px', color: 'var(--muted)' }}>
                <th style={{ padding: '12px 16px' }}>USER</th>
                <th style={{ padding: '12px 16px' }}>ROLE</th>
                <th style={{ padding: '12px 16px' }}>LANGUAGE CREDENTIALS</th>
                <th style={{ padding: '12px 16px' }}>ASSIGNED QUEUE</th>
                <th style={{ padding: '12px 16px' }}>LAST ACTIVE</th>
                <th style={{ padding: '12px 16px' }}>STATUS</th>
                <th style={{ padding: '12px 16px' }}>ACTIONS</th>
              </tr>
            </thead>
            <tbody>
              {filteredUsers.map((u) => (
                <tr
                  key={u.id}
                  style={{ borderBottom: '1px solid var(--line)', cursor: 'pointer' }}
                  onClick={() => setSelectedUser(u)}
                >
                  <td style={{ padding: '14px 16px' }}>
                    <div style={{ display: 'flex', alignItems: 'center', gap: '10px' }}>
                      <span className={`avatar avatar-${u.color}`} style={{ width: '32px', height: '32px', borderRadius: '50%', display: 'grid', placeItems: 'center', fontWeight: 700, fontSize: '12px', color: '#fff' }}>
                        {u.name.split(' ').map((x) => x[0]).join('')}
                      </span>
                      <div>
                        <strong style={{ fontSize: '14px', display: 'block' }}>{u.name}</strong>
                        <span style={{ fontSize: '12px', color: 'var(--muted)' }}>{u.email}</span>
                      </div>
                    </div>
                  </td>
                  <td style={{ padding: '14px 16px' }}>
                    <Badge tone={u.role === 'Project Owner' ? 'violet' : u.role === 'Reviewer' ? 'green' : 'neutral'}>
                      {u.role}
                    </Badge>
                  </td>
                  <td style={{ padding: '14px 16px', fontSize: '13px' }}>
                    {u.languageCred}
                  </td>
                  <td style={{ padding: '14px 16px', fontSize: '13px', fontWeight: 600 }}>
                    {u.assignedQueue}
                  </td>
                  <td style={{ padding: '14px 16px', fontSize: '12px', color: 'var(--muted)' }}>
                    {u.lastActive}
                  </td>
                  <td style={{ padding: '14px 16px' }}>
                    <Badge tone={u.status === 'ACTIVE' ? 'green' : u.status === 'LOCKED' ? 'red' : 'amber'}>
                      {u.status}
                    </Badge>
                  </td>
                  <td style={{ padding: '14px 16px' }} onClick={(e) => e.stopPropagation()}>
                    <Button variant="ghost" onClick={() => setSelectedUser(u)}>
                      Manage →
                    </Button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </Section>

      {/* User Detail & Granular Permissions Drawer (Screen 31 BY1P4) */}
      <Drawer
        isOpen={Boolean(selectedUser)}
        onClose={() => setSelectedUser(null)}
        title={selectedUser ? `${selectedUser.name} · User Detail` : 'User Detail'}
      >
        {selectedUser && (
          <div style={{ display: 'flex', flexDirection: 'column', gap: '20px' }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', background: 'var(--panel)', border: '1px solid var(--line)', padding: '16px', borderRadius: '10px' }}>
              <div style={{ display: 'flex', alignItems: 'center', gap: '12px' }}>
                <span className={`avatar avatar-${selectedUser.color}`} style={{ width: '44px', height: '44px', borderRadius: '50%', display: 'grid', placeItems: 'center', fontWeight: 700, fontSize: '16px', color: '#fff' }}>
                  {selectedUser.name.split(' ').map((x) => x[0]).join('')}
                </span>
                <div>
                  <h3 style={{ margin: 0, fontSize: '16px' }}>{selectedUser.name}</h3>
                  <span style={{ fontSize: '12px', color: 'var(--muted)' }}>{selectedUser.email}</span>
                </div>
              </div>
              <Badge tone={selectedUser.status === 'ACTIVE' ? 'green' : 'red'}>
                {selectedUser.status}
              </Badge>
            </div>

            <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '12px', fontSize: '13px' }}>
              <div>
                <span style={{ fontSize: '11px', color: 'var(--muted)', display: 'block' }}>WORKSPACE ROLE</span>
                <select
                  value={selectedUser.role}
                  onChange={(e) => setSelectedUser({ ...selectedUser, role: e.target.value })}
                  style={{ width: '100%', padding: '6px 10px', borderRadius: '6px', border: '1px solid var(--line)' }}
                >
                  <option value="Reviewer">Reviewer</option>
                  <option value="Project Owner">Project Owner</option>
                  <option value="Annotator">Annotator</option>
                  <option value="Adjudicator">Adjudicator</option>
                </select>
              </div>
              <div>
                <span style={{ fontSize: '11px', color: 'var(--muted)', display: 'block' }}>REVIEWER ID</span>
                <span className="mono" style={{ fontWeight: 600 }}>{selectedUser.reviewerId}</span>
              </div>
              <div>
                <span style={{ fontSize: '11px', color: 'var(--muted)', display: 'block' }}>LANGUAGE CREDENTIAL</span>
                <span>{selectedUser.languageCred}</span>
              </div>
              <div>
                <span style={{ fontSize: '11px', color: 'var(--muted)', display: 'block' }}>MFA STATUS</span>
                <span style={{ color: selectedUser.mfaEnabled ? 'var(--forest)' : 'var(--amber)', fontWeight: 600 }}>
                  {selectedUser.mfaEnabled ? 'Enabled ✓' : 'Disabled'}
                </span>
              </div>
            </div>

            {/* Current Workload & Metrics */}
            <div style={{ background: 'var(--mint)', padding: '14px 18px', borderRadius: '8px' }}>
              <strong style={{ display: 'block', fontSize: '12px', color: 'var(--forest)', marginBottom: '8px' }}>
                CURRENT WORKLOAD & SLA METRICS
              </strong>
              <div style={{ fontSize: '13px', lineHeight: 1.6 }}>
                <div>• <strong>{selectedUser.assignedQueue}</strong> · 3 near SLA deadline</div>
                <div>• <strong>{selectedUser.agreement}</strong> agreement rate · {selectedUser.corrections}</div>
                <div>• Median review time: <strong>{selectedUser.medianTime}</strong></div>
              </div>
            </div>

            {/* Granular Permissions Checklist */}
            <div>
              <strong style={{ display: 'block', fontSize: '13px', marginBottom: '10px' }}>
                Permissions & Scopes (Least Privilege)
              </strong>
              <div style={{ display: 'flex', flexDirection: 'column', gap: '8px' }}>
                {[
                  { key: 'viewCandidate', label: 'View candidate corpus', desc: 'Read-only access to unverified batches' },
                  { key: 'readStaged', label: 'Read all staged datasets', desc: 'Explore staging corpus splits' },
                  { key: 'editTranslations', label: 'Edit translations', desc: 'Submit inline candidate corrections' },
                  { key: 'blindReview', label: 'Participate in blind second review', desc: 'Independently verify masked pairs' },
                  { key: 'promoteGold', label: 'Promote records to Gold', desc: 'Grant final dataset release authorization' },
                  { key: 'manageKeys', label: 'Manage API keys & webhooks', desc: 'System administrative access' }
                ].map((perm) => (
                  <label key={perm.key} style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '8px 12px', background: 'var(--panel)', border: '1px solid var(--line)', borderRadius: '6px' }}>
                    <div>
                      <strong style={{ display: 'block', fontSize: '13px' }}>{perm.label}</strong>
                      <span style={{ fontSize: '11px', color: 'var(--muted)' }}>{perm.desc}</span>
                    </div>
                    <input
                      type="checkbox"
                      checked={Boolean(selectedUser.permissions[perm.key as keyof typeof selectedUser.permissions])}
                      onChange={(e) =>
                        setSelectedUser({
                          ...selectedUser,
                          permissions: {
                            ...selectedUser.permissions,
                            [perm.key]: e.target.checked
                          }
                        })
                      }
                    />
                  </label>
                ))}
              </div>
            </div>

            {/* User Action Buttons */}
            <div style={{ display: 'flex', gap: '8px', borderTop: '1px solid var(--line)', paddingTop: '16px' }}>
              <Button
                variant="secondary"
                onClick={() => handleResetMFA(selectedUser)}
              >
                Reset MFA
              </Button>
              <Button
                variant={selectedUser.status === 'LOCKED' ? 'primary' : 'danger'}
                onClick={() => handleToggleStatus(selectedUser)}
              >
                {selectedUser.status === 'LOCKED' ? 'Unlock Account' : 'Suspend Account'}
              </Button>
              <Button
                variant="primary"
                onClick={handleSaveUserChanges}
                style={{ marginLeft: 'auto' }}
              >
                Save Changes
              </Button>
            </div>
          </div>
        )}
      </Drawer>

      {/* Invite User Modal (Screen 30 UybRb) */}
      {showInviteModal && (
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
            <h3 style={{ margin: '0 0 8px 0', fontSize: '18px' }}>Invite Collaborator</h3>
            <p style={{ fontSize: '13px', color: 'var(--muted)', margin: '0 0 16px 0' }}>
              Send an invitation link with pre-assigned dialect proficiency and review quota.
            </p>

            <div style={{ marginBottom: '14px' }}>
              <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, marginBottom: '4px' }}>
                Email address *
              </label>
              <input
                type="email"
                placeholder="colleague@example.org"
                value={inviteEmail}
                onChange={(e) => setInviteEmail(e.target.value)}
                style={{ width: '100%', padding: '8px 12px', borderRadius: '6px', border: '1px solid var(--line)' }}
              />
            </div>

            <div style={{ marginBottom: '14px' }}>
              <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, marginBottom: '4px' }}>
                Role *
              </label>
              <select
                value={inviteRole}
                onChange={(e) => setInviteRole(e.target.value)}
                style={{ width: '100%', padding: '8px 10px', borderRadius: '6px', border: '1px solid var(--line)' }}
              >
                <option value="Reviewer">Reviewer (Linguistic verification)</option>
                <option value="Annotator">Annotator (Parallel corpus collection)</option>
                <option value="Adjudicator">Adjudicator (Dispute resolution)</option>
                <option value="Admin">Admin (Full system access)</option>
              </select>
            </div>

            <div style={{ marginBottom: '14px' }}>
              <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, marginBottom: '4px' }}>
                Dialect proficiency *
              </label>
              <input
                type="text"
                value={inviteDialect}
                onChange={(e) => setInviteDialect(e.target.value)}
                style={{ width: '100%', padding: '8px 12px', borderRadius: '6px', border: '1px solid var(--line)' }}
              />
            </div>

            <div style={{ marginBottom: '20px' }}>
              <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, marginBottom: '4px' }}>
                Daily review quota *
              </label>
              <input
                type="text"
                value={inviteQuota}
                onChange={(e) => setInviteQuota(e.target.value)}
                style={{ width: '100%', padding: '8px 12px', borderRadius: '6px', border: '1px solid var(--line)' }}
              />
            </div>

            <div style={{ display: 'flex', justifyContent: 'flex-end', gap: '10px' }}>
              <Button variant="secondary" onClick={() => setShowInviteModal(false)}>
                Cancel
              </Button>
              <Button variant="primary" onClick={handleSendInvite} disabled={!inviteEmail.trim()}>
                Send Invitation
              </Button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};
