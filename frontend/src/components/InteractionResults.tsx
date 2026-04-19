import React, { useState } from 'react';

interface Props {
  results: any;
}

const severityConfig: Record<string, { icon: string; label: string; color: string }> = {
  major: { icon: '🔴', label: 'MAJOR', color: '#dc2626' },
  contraindicated: { icon: '⛔', label: 'CONTRAINDICATED', color: '#7f1d1d' },
  moderate: { icon: '🟡', label: 'MODERATE', color: '#d97706' },
  minor: { icon: '🟢', label: 'MINOR', color: '#16a34a' },
  none: { icon: '✅', label: 'NONE', color: '#22c55e' },
};

const InteractionResults: React.FC<Props> = ({ results }) => {
  const [expandedIdx, setExpandedIdx] = useState<number | null>(null);

  const priorityConfig: Record<string, { icon: string; label: string }> = {
    urgent: { icon: '🚨', label: 'URGENT' },
    high: { icon: '⚠️', label: 'HIGH PRIORITY' },
    general: { icon: 'ℹ️', label: 'GENERAL' },
  };

  return (
    <div className="interaction-results">
      {/* Interactions Found */}
      {results.interactions_found.length > 0 ? (
        <div className="interactions-list">
          <h3 className="section-title">⚠️ Interactions Found</h3>
          {results.interactions_found.map((interaction: any, idx: number) => {
            const config = severityConfig[interaction.severity] || severityConfig.none;
            const isExpanded = expandedIdx === idx;
            return (
              <div key={idx} className={`interaction-card severity-card-${interaction.severity}`}>
                <div
                  className="interaction-header"
                  onClick={() => setExpandedIdx(isExpanded ? null : idx)}
                >
                  <div className="interaction-drugs">
                    <span className="drug-badge">{interaction.drug1}</span>
                    <span className="interaction-arrow">⟷</span>
                    <span className="drug-badge">{interaction.drug2}</span>
                  </div>
                  <div className="interaction-meta">
                    <span className="severity-badge" style={{ color: config.color }}>
                      {config.icon} {config.label}
                    </span>
                    <span className="expand-icon">{isExpanded ? '▲' : '▼'}</span>
                  </div>
                </div>

                {isExpanded && (
                  <div className="interaction-details">
                    <div className="detail-row">
                      <strong>Description:</strong>
                      <p>{interaction.description}</p>
                    </div>
                    <div className="detail-row">
                      <strong>Mechanism:</strong>
                      <p>{interaction.mechanism}</p>
                    </div>
                    {interaction.clinical_significance && (
                      <div className="detail-row">
                        <strong>Clinical Significance:</strong>
                        <p>{interaction.clinical_significance}</p>
                      </div>
                    )}
                    <div className="detail-row recommendation-box">
                      <strong>💡 Recommendation:</strong>
                      <p>{interaction.recommendation}</p>
                    </div>
                  </div>
                )}
              </div>
            );
          })}
        </div>
      ) : (
        <div className="no-interactions">
          <span className="no-int-icon">✅</span>
          <h3>No Known Interactions Found</h3>
          <p>No significant interactions were found between the selected drugs in our database. Always verify with a pharmacist.</p>
        </div>
      )}

      {/* Safe Pairs */}
      {results.no_interaction_pairs.length > 0 && (
        <div className="safe-pairs">
          <h3 className="section-title">✅ No Known Interactions</h3>
          <div className="safe-pairs-grid">
            {results.no_interaction_pairs.map((pair: any, idx: number) => (
              <div key={idx} className="safe-pair-card">
                <span>{pair.drug1}</span>
                <span className="safe-connector">✓</span>
                <span>{pair.drug2}</span>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Recommendations */}
      <div className="recommendations">
        <h3 className="section-title">📋 Clinical Recommendations</h3>
        {results.recommendations.map((rec: any, idx: number) => {
          const pConfig = priorityConfig[rec.priority] || priorityConfig.general;
          return (
            <div key={idx} className={`recommendation-item priority-${rec.priority}`}>
              <span className="rec-icon">{pConfig.icon}</span>
              <div>
                <span className="rec-priority">{pConfig.label}</span>
                <p>{rec.text}</p>
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
};

export default InteractionResults;
