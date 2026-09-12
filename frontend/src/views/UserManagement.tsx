import React, { useState, useEffect } from 'react';
import { PageTitle } from '../components/common/PageTitle';
import { Section } from '../components/common/Section';
import { Button } from '../components/common/Button';
import { Badge } from '../components/common/Badge';
import { fetchPlatformUsers } from '../services/api';

const DEFAULT_USERS = [
  { name: 'Vineet Kukreti', role: 'Project Owner', assigned: '—', agreement: '—', lastActive: 'Just now', color: 'coral' },
  { name: 'Anita Sharma', role: 'Bilingual Reviewer', assigned: '214', agreement: '89%', lastActive: '12 min ago', color: 'coral' },
  { name: 'Rakesh Kandari', role: 'Bilingual Reviewer', assigned: '176', agreement: '84%', lastActive: '41 min ago', color: 'blue' },
  { name: 'Priya Mehta', role: 'Adjudicator', assigned: '32', agreement: '—', lastActive: '2 hr ago', color: 'violet' }
];

export const UserManagement: React.FC = () => {
  const [users, setUsers] = useState(DEFAULT_USERS);
  const [dbLoaded, setDbLoaded] = useState(false);

  useEffect(() => {
    fetchPlatformUsers().then((data) => {
      if (data && data.length > 0) {
        const mapped = data.map((u: any, idx: number) => {
          const colors = ['coral', 'blue', 'violet', 'teal'];
          const roleStr = u.roles && u.roles.length > 0
            ? u.roles.map((r: string) => r.charAt(0).toUpperCase() + r.slice(1)).join(', ')
            : 'Reviewer';
          return {
            name: u.display_name || u.email?.split('@')[0] || 'User',
            role: roleStr,
            assigned: '45',
            agreement: '92%',
            lastActive: 'Active today',
            color: colors[idx % colors.length]
          };
        });
        setUsers(mapped);
        setDbLoaded(true);
      }
    });
  }, []);

  return (
    <div className="users-management-view">
      <PageTitle
        eyebrow="ADMIN / ACCESS CONTROL"
        title="Users & Reviewer Roles"
        subtitle="Manage bilingual annotator permissions, adjudicators, and release managers."
        action={<Button variant="primary">Add Teammate <span>+</span></Button>}
      />

      <Section title="Active Workspace Members">
        <div className="users-table">
          <div className="table-head">
            <span>MEMBER</span>
            <span>ROLE</span>
            <span>ASSIGNED</span>
            <span>AGREEMENT</span>
            <span>LAST ACTIVE</span>
            <span>STATUS</span>
          </div>
          {users.map((u) => (
            <div className="table-row" key={u.name}>
              <span className="user-name">
                <span className={`avatar avatar-${u.color}`}>{u.name.split(' ').map((x) => x[0]).join('')}</span>
                <strong>{u.name}</strong>
              </span>
              <span><Badge tone={u.role === 'Project Owner' ? 'violet' : u.role === 'Adjudicator' ? 'red' : 'blue'}>{u.role}</Badge></span>
              <span>{u.assigned}</span>
              <span>{u.agreement}</span>
              <span className="muted">{u.lastActive}</span>
              <span><Badge tone="green">Active</Badge></span>
            </div>
          ))}
        </div>
      </Section>
    </div>
  );
};
