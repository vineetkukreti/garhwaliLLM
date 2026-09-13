import React from 'react';
import { Route, UserRole } from '../types';
import { ZoneId, getCurrentUser } from '../auth/authService';

interface PermissionDeniedProps {
  attemptedRoute: Route;
  requiredZone: ZoneId;
  zoneName: string;
  minRole: UserRole;
  currentRole: UserRole;
  onNavigate: (route: Route) => void;
  onSwitchUser?: () => void;
}

export const PermissionDenied: React.FC<PermissionDeniedProps> = ({
  attemptedRoute,
  requiredZone,
  zoneName,
  minRole,
  currentRole,
  onNavigate,
  onSwitchUser
}) => {
  const user = getCurrentUser();

  const getReturnRoute = (): Route => {
    if (currentRole === 'reviewer') return 'queue';
    if (currentRole === 'explorer') return 'annotate';
    return 'dashboard';
  };

  return (
    <div
      id="K7OWc"
      style={{
        minHeight: '70vh',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        padding: '32px 16px'
      }}
    >
      <div
        style={{
          maxWidth: '560px',
          width: '100%',
          background: 'var(--card-bg, #FFFFFF)',
          border: '1px solid var(--border-color, #E1E6E2)',
          borderRadius: '16px',
          padding: '36px 32px',
          boxShadow: '0 8px 30px rgba(0, 0, 0, 0.08)',
          textAlign: 'center'
        }}
      >
        {/* Shield / Barrier Icon */}
        <div
          style={{
            width: '64px',
            height: '64px',
            borderRadius: '50%',
            background: '#FEF2F2',
            border: '2px solid #FCA5A5',
            color: '#B91C1C',
            display: 'inline-flex',
            alignItems: 'center',
            justifyContent: 'center',
            fontSize: '28px',
            marginBottom: '18px'
          }}
        >
          🔒
        </div>

        {/* Zone Badge */}
        <div style={{ marginBottom: '10px' }}>
          <span
            style={{
              fontSize: '11px',
              fontWeight: 800,
              letterSpacing: '1px',
              textTransform: 'uppercase',
              color: '#B91C1C',
              background: '#FEE2E2',
              padding: '4px 12px',
              borderRadius: '12px'
            }}
          >
            {requiredZone} · {zoneName}
          </span>
        </div>

        <h1 style={{ fontSize: '22px', fontWeight: 800, color: '#19211E', margin: '0 0 10px 0' }}>
          Access Restricted / Permission Denied
        </h1>

        <p style={{ fontSize: '14px', color: '#55665E', lineHeight: 1.5, margin: '0 0 24px 0' }}>
          You do not have access to <strong>/{attemptedRoute}</strong>.
          Kafal AI enforces strict role and zone segregation across Public, Contributor, Reviewer, and Admin workstations.
        </p>

        {/* User context card */}
        <div
          style={{
            background: 'var(--bg-subtle, #F8FAF9)',
            border: '1px solid var(--border-color, #E2E8F0)',
            borderRadius: '10px',
            padding: '14px 18px',
            textAlign: 'left',
            marginBottom: '28px'
          }}
        >
          <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '8px' }}>
            <span style={{ fontSize: '12px', color: '#66766F', fontWeight: 600 }}>Active User:</span>
            <span style={{ fontSize: '12px', fontWeight: 700, color: '#19211E' }}>{user.name} (@{user.username})</span>
          </div>
          <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '8px' }}>
            <span style={{ fontSize: '12px', color: '#66766F', fontWeight: 600 }}>Your Role:</span>
            <span style={{ fontSize: '12px', fontWeight: 700, color: currentRole === 'reviewer' ? '#5B21B6' : '#1D4ED8' }}>
              {user.roleTitle}
            </span>
          </div>
          <div style={{ display: 'flex', justifyContent: 'space-between' }}>
            <span style={{ fontSize: '12px', color: '#66766F', fontWeight: 600 }}>Required Clearance: </span>
            <span style={{ fontSize: '12px', fontWeight: 800, color: '#B91C1C' }}>
              {minRole === 'admin' ? 'Administrator (Vineet Kukreti)' : 'Bilingual Reviewer (Anita Sharma)'}
            </span>
          </div>
        </div>

        {/* Action buttons */}
        <div style={{ display: 'flex', flexDirection: 'column', gap: '10px' }}>
          <button
            onClick={() => onNavigate(getReturnRoute())}
            style={{
              width: '100%',
              padding: '12px 18px',
              borderRadius: '8px',
              border: 'none',
              background: '#1B4332',
              color: '#FFFFFF',
              fontSize: '14px',
              fontWeight: 700,
              cursor: 'pointer',
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
              gap: '8px'
            }}
          >
            <span>← Return to My Authorized Studio</span>
          </button>

          <button
            onClick={() => {
              if (onSwitchUser) {
                onSwitchUser();
              } else {
                onNavigate('login');
              }
            }}
            style={{
              width: '100%',
              padding: '10px 18px',
              borderRadius: '8px',
              border: '1px solid #CBD5E1',
              background: 'transparent',
              color: '#19211E',
              fontSize: '13px',
              fontWeight: 600,
              cursor: 'pointer'
            }}
          >
            Switch Account / Sign In as Admin (vineet / vineet)
          </button>

          <button
            onClick={() => onNavigate('workflow')}
            style={{
              background: 'transparent',
              border: 'none',
              color: '#55665E',
              fontSize: '12px',
              textDecoration: 'underline',
              cursor: 'pointer',
              marginTop: '4px'
            }}
          >
            View Screen & Zone Architecture in Workflow Map (00)
          </button>
        </div>
      </div>
    </div>
  );
};
