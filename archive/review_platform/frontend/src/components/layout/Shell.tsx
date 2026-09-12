import React, { useState, ReactNode } from 'react';
import { Route } from '../../types';
import { Sidebar } from './Sidebar';
import { Topbar } from './Topbar';

type ShellProps = {
  route: Route;
  setRoute: (route: Route) => void;
  children: ReactNode;
};

export const Shell: React.FC<ShellProps> = ({ route, setRoute, children }) => {
  const [mobileOpen, setMobileOpen] = useState(false);

  return (
    <div className="app-shell">
      <Sidebar
        currentRoute={route}
        onNavigate={setRoute}
        mobileOpen={mobileOpen}
        onCloseMobile={() => setMobileOpen(false)}
      />
      <div className="content">
        <Topbar
          currentRoute={route}
          onOpenMobile={() => setMobileOpen(true)}
          onNavigate={setRoute}
        />
        <main className="main-content">
          {children}
        </main>
      </div>
    </div>
  );
};
