import React, { useState } from 'react';

interface Props {
  sideEffects: any;
}

const SideEffectsPanel: React.FC<Props> = ({ sideEffects }) => {
  const [view, setView] = useState<'by_drug' | 'by_severity'>('by_drug');

  const severityOrder = ['major', 'moderate', 'minor'];
  const severityColors: Record<string, string> = {
    major: '#dc2626',
    moderate: '#d97706',
    minor: '#16a34a',
  };
  const severityIcons: Record<string, string> = {
    major: '🔴',
    moderate: '🟡',
    minor: '🟢',
  };

  return (
    <div className="side-effects-panel">
      <div className="se-header">
        <h3>📊 Side Effects Analysis</h3>
        <div className="view-toggle">
          <button
            className={`toggle-btn ${view === 'by_drug' ? 'active' : ''}`}
            onClick={() => setView('by_drug')}
          >
            By Drug
          </button>
          <button
            className={`toggle-btn ${view === 'by_severity' ? 'active' : ''}`}
            onClick={() => setView('by_severity')}
          >
            By Severity
          </button>
        </div>
      </div>

      {view === 'by_drug' && (
        <div className="by-drug-view">
          {Object.entries(sideEffects.by_drug).map(([drug, effects]: [string, any]) => (
            <div key={drug} className="drug-effects-card">
              <h4 className="drug-effects-name">💊 {drug}</h4>
              <div className="effects-list">
                {effects.map((effect: any, idx: number) => (
                  <div key={idx} className="effect-item">
                    <span
                      className="effect-severity-dot"
                      style={{ backgroundColor: severityColors[effect.severity] || '#6b7280' }}
                    />
                    <span className="effect-name">{effect.effect}</span>
                    <span className="effect-frequency">{effect.frequency}</span>
                    <span
                      className="effect-severity-label"
                      style={{ color: severityColors[effect.severity] || '#6b7280' }}
                    >
                      {severityIcons[effect.severity]} {effect.severity}
                    </span>
                  </div>
                ))}
              </div>
            </div>
          ))}
        </div>
      )}

      {view === 'by_severity' && (
        <div className="by-severity-view">
          {severityOrder.map(sev => {
            const effects = sideEffects.by_severity[sev] || [];
            if (effects.length === 0) return null;
            return (
              <div key={sev} className={`severity-group severity-group-${sev}`}>
                <h4 style={{ color: severityColors[sev] }}>
                  {severityIcons[sev]} {sev.toUpperCase()} ({effects.length})
                </h4>
                <div className="severity-effects-grid">
                  {effects.map((effect: any, idx: number) => (
                    <div key={idx} className="severity-effect-card">
                      <span className="se-drug-tag">{effect.drug}</span>
                      <span className="se-effect-name">{effect.effect}</span>
                      <span className="se-frequency">{effect.frequency}</span>
                    </div>
                  ))}
                </div>
              </div>
            );
          })}
        </div>
      )}

      <div className="se-legend">
        <span>Legend:</span>
        {severityOrder.map(sev => (
          <span key={sev} className="legend-item">
            <span style={{ color: severityColors[sev] }}>{severityIcons[sev]}</span> {sev}
          </span>
        ))}
      </div>
    </div>
  );
};

export default SideEffectsPanel;
