import React, { useState, ReactNode } from 'react';
import { Route, UserRole } from '../../types';
import { Sidebar } from './Sidebar';
import { Topbar } from './Topbar';

type ShellProps = {
  route: Route;
  setRoute: (route: Route) => void;
  children: ReactNode;
  onLogout: () => void;
  userRole?: UserRole;
  onRoleChange?: (role: UserRole) => void;
};

export const Shell: React.FC<ShellProps> = ({
  route,
  setRoute,
  children,
  onLogout,
  userRole = 'admin',
  onRoleChange
}) => {
  const [mobileOpen, setMobileOpen] = useState(false);

  return (
    <div className="app-shell">
      <Sidebar
        currentRoute={route}
        onNavigate={setRoute}
        mobileOpen={mobileOpen}
        onCloseMobile={() => setMobileOpen(false)}
        userRole={userRole}
        onRoleChange={onRoleChange}
      />
      <div className="content">
        <Topbar
          currentRoute={route}
          onOpenMobile={() => setMobileOpen(true)}
          onNavigate={setRoute}
          onLogout={onLogout}
          userRole={userRole}
          onRoleChange={onRoleChange}
        />
        <main className="main-content">
          {children}
        </main>
        <footer className="workspace-footer">
          <div className="workspace-footer-inner">
            <span className="workspace-footer-brand">कafal AI · Himalayan Cultural AI</span>
            <div className="workspace-footer-links">
              <button onClick={() => setRoute('portal')}>Public Portal</button>
              <button onClick={() => setRoute('about')}>About Founder</button>
              <button onClick={() => setRoute('manifesto')}>Cultural Manifesto</button>
              <button onClick={() => setRoute('research')}>Open Research</button>
              <button onClick={() => setRoute('contact')}>Contact Us</button>
            </div>
            <span className="workspace-footer-copy">© 2024–2026 Devbhoomi Uttarakhand</span>
          </div>
        </footer>
      </div>
    </div>
  );
};
