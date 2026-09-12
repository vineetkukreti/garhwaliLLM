import React from 'react';
import { Route } from '../types';
import { PageTitle } from '../components/common/PageTitle';
import { Section } from '../components/common/Section';
import { StatCard } from '../components/common/StatCard';
import { Progress } from '../components/common/Progress';
import { Button } from '../components/common/Button';
import { Badge } from '../components/common/Badge';

export const Dashboard: React.FC<{ onNavigate: (route: Route) => void }> = ({ onNavigate }) => {
  return (
    <div className="dashboard-view">
      <PageTitle
        eyebrow="WORKSPACE OVERVIEW · 11 SEPTEMBER 2026"
        title="Good afternoon, Vineet"
        subtitle="Your unified Garhwali MT research & data platform is active. Model checkpoints and quality gates are in sync."
        action={
          <div className="dash-actions">
            <Button variant="secondary" onClick={() => onNavigate('playground')}>
              ⚡ Model Playground
            </Button>
            <Button variant="primary" onClick={() => onNavigate('queue')}>
              Open Review Queue <span>→</span>
            </Button>
          </div>
        }
      />

      {/* Main Stat Grid */}
      <div className="stat-grid">
        <StatCard
          label="My Review Queue"
          value="8"
          hint="5 sentence pairs · 3 lexemes"
          tone="amber"
        />
        <StatCard
          label="Corpus Verification"
          value="74%"
          hint="847 linguistic records reviewed"
          tone="green"
        >
          <Progress value={74} tone="green" />
        </StatCard>
        <StatCard
          label="Needs Adjudication"
          value="2"
          hint="Conflicting reviewer decisions"
          tone="red"
        />
        <StatCard
          label="Active Model Checkpoint"
          value="v3.0"
          hint="mT5-small (chrF++ 78.4, 6GB GPU)"
          tone="violet"
        />
      </div>

      {/* Two Column Grid */}
      <div className="dashboard-grid">
        <Section
          title="Active Workflows"
          action={
            <button className="text-button" onClick={() => onNavigate('queue')}>
              View all →
            </button>
          }
        >
          <div className="task-list">
            <button className="task-row" onClick={() => onNavigate('playground')}>
              <div className="task-icon">⚡</div>
              <div className="task-copy">
                <strong>Model Playground & Live Audio</strong>
                <small>Test translation, STT & TTS with 37 voice presets</small>
                <Progress value={100} tone="green" />
              </div>
              <div className="task-status">
                <Badge tone="green">Ready</Badge>
                <span>→</span>
              </div>
            </button>

            <button className="task-row" onClick={() => onNavigate('benchmark')}>
              <div className="task-icon">📊</div>
              <div className="task-copy">
                <strong>Diagnostic Level Tester</strong>
                <small>18 linguistic capability test cases across 6 tiers</small>
                <Progress value={78} tone="green" />
              </div>
              <div className="task-status">
                <Badge tone="teal">78% Pass</Badge>
                <span>→</span>
              </div>
            </button>

            <button className="task-row" onClick={() => onNavigate('annotate')}>
              <div className="task-icon">✎</div>
              <div className="task-copy">
                <strong>Data Annotation Studio</strong>
                <small>Bilingual seed mode & native Garhwali elicitation</small>
                <Progress value={45} tone="blue" />
              </div>
              <div className="task-status">
                <Badge tone="violet">14 Done Today</Badge>
                <span>→</span>
              </div>
            </button>

            <button className="task-row" onClick={() => onNavigate('review')}>
              <div className="task-icon">↔</div>
              <div className="task-copy">
                <strong>Hindi → Garhwali Review Batch B-03</strong>
                <small>5 records assigned for first review</small>
                <Progress value={62} tone="amber" />
              </div>
              <div className="task-status">
                <Badge tone="amber">In Progress</Badge>
                <span>→</span>
              </div>
            </button>
          </div>
        </Section>

        <Section
          title="Quality & Leakage Pulse"
          action={
            <button className="text-button" onClick={() => onNavigate('analytics')}>
              Full Analytics →
            </button>
          }
        >
          <div className="pulse">
            <div className="pulse-number">12.4%</div>
            <div>
              <strong>flagged this week</strong>
              <p>Most frequent violation: Hindi leakage in copula</p>
            </div>
          </div>

          <div className="bar-list">
            <div className="bar-row">
              <div>
                <span>Hindi leakage (copula/aspect)</span>
                <b>46%</b>
              </div>
              <Progress value={46} tone="red" />
            </div>
            <div className="bar-row">
              <div>
                <span>Morphology & Agreement</span>
                <b>28%</b>
              </div>
              <Progress value={28} tone="blue" />
            </div>
            <div className="bar-row">
              <div>
                <span>Dialect variation</span>
                <b>16%</b>
              </div>
              <Progress value={16} tone="teal" />
            </div>
            <div className="bar-row">
              <div>
                <span>Orthography & other</span>
                <b>10%</b>
              </div>
              <Progress value={10} tone="gray" />
            </div>
          </div>
        </Section>
      </div>

      {/* Recent Activity */}
      <Section
        title="Recent Activity & Audit"
        action={
          <button className="text-button" onClick={() => onNavigate('audit')}>
            Audit explorer →
          </button>
        }
      >
        <div className="activity-list">
          <div className="activity">
            <span className="avatar avatar-coral">AS</span>
            <div>
              <strong>Anita Sharma</strong> <span>marked a pair as needs correction:</span>
              <b>V3-B03-0139</b>
            </div>
            <time>12 min ago</time>
          </div>
          <div className="activity">
            <span className="avatar avatar-blue">RK</span>
            <div>
              <strong>Rakesh Kandari</strong> <span>approved a morphology cell:</span>
              <b>MORPH-COPULA-PRESENT / 1sg (छौं)</b>
            </div>
            <time>41 min ago</time>
          </div>
          <div className="activity">
            <span className="avatar avatar-violet">PM</span>
            <div>
              <strong>Priya Mehta</strong> <span>opened an adjudication conflict:</span>
              <b>V3-B02-0088</b>
            </div>
            <time>2 hr ago</time>
          </div>
        </div>
      </Section>
    </div>
  );
};
