import React, { useState, useEffect } from 'react';
import { getAllDrugs, getDrugInfo } from '../utils/api';

const DrugInfo: React.FC = () => {
  const [allDrugs, setAllDrugs] = useState<any[]>([]);
  const [selectedDrug, setSelectedDrug] = useState<string>('');
  const [drugInfo, setDrugInfo] = useState<any>(null);
  const [loading, setLoading] = useState(false);
  const [searchFilter, setSearchFilter] = useState('');

  useEffect(() => {
    getAllDrugs().then(res => setAllDrugs(res.data)).catch(console.error);
  }, []);

  const handleSelect = async (drugName: string) => {
    setSelectedDrug(drugName);
    setLoading(true);
    try {
      const res = await getDrugInfo(drugName);
      setDrugInfo(res.data);
    } catch (err) {
      console.error(err);
    }
    setLoading(false);
  };

  const filtered = allDrugs.filter(d =>
    d.name.toLowerCase().includes(searchFilter.toLowerCase()) ||
    d.class.toLowerCase().includes(searchFilter.toLowerCase())
  );

  const severityColors: Record<string, string> = {
    major: '#dc2626', moderate: '#d97706', minor: '#16a34a',
  };

  const classColors: Record<string, string> = {
    'Anticoagulant': '#f59e0b', 'NSAID': '#ef4444', 'Antibiotic': '#3b82f6',
    'Antidepressant': '#8b5cf6', 'Antihypertensive': '#06b6d4',
    'Antidiabetic': '#10b981', 'Statin': '#f97316', 'Opioid': '#dc2626',
    'Benzodiazepine': '#7c3aed', 'PPI': '#0ea5e9', 'Analgesic': '#84cc16',
  };

  return (
    <div className="drug-info-page">
      <div className="drug-info-sidebar">
        <div className="sidebar-header">
          <h3>💊 Drug Database</h3>
          <input
            className="sidebar-search"
            placeholder="Filter drugs..."
            value={searchFilter}
            onChange={e => setSearchFilter(e.target.value)}
          />
        </div>
        <div className="drug-list">
          {filtered.map(drug => (
            <div
              key={drug.name}
              className={`drug-list-item ${selectedDrug === drug.name ? 'active' : ''}`}
              onClick={() => handleSelect(drug.name)}
            >
              <span className="list-drug-name">{drug.name}</span>
              <span
                className="list-drug-class"
                style={{ color: classColors[drug.class] || '#6b7280' }}
              >
                {drug.class}
              </span>
            </div>
          ))}
        </div>
      </div>

      <div className="drug-info-main">
        {loading && (
          <div className="info-loading">
            <div className="loader-ring" />
            <p>Loading drug information...</p>
          </div>
        )}

        {!loading && !drugInfo && (
          <div className="info-empty">
            <span className="info-empty-icon">🔬</span>
            <h3>Select a drug to view detailed information</h3>
            <p>Click any drug from the list to view its mechanism of action, side effects, interactions, and more.</p>
          </div>
        )}

        {!loading && drugInfo && (
          <div className="drug-detail">
            {/* Header */}
            <div className="detail-header">
              <div>
                <h2 className="detail-name">{drugInfo.name}</h2>
                <p className="detail-generic">{drugInfo.generic_name}</p>
                <div className="detail-brands">
                  {(drugInfo.brand_names || []).map((b: string) => (
                    <span key={b} className="brand-tag">{b}</span>
                  ))}
                </div>
              </div>
              <div
                className="class-badge-large"
                style={{ borderColor: classColors[drugInfo.class] || '#6b7280', color: classColors[drugInfo.class] || '#6b7280' }}
              >
                {drugInfo.class}
              </div>
            </div>

            {/* Description */}
            <div className="detail-card">
              <h4>📝 Description</h4>
              <p>{drugInfo.description}</p>
            </div>

            {/* Mechanism */}
            <div className="detail-card">
              <h4>⚙️ Mechanism of Action</h4>
              <p>{drugInfo.mechanism}</p>
            </div>

            {/* Uses */}
            <div className="detail-card">
              <h4>✅ Clinical Uses</h4>
              <div className="uses-grid">
                {(drugInfo.uses || []).map((use: string, i: number) => (
                  <span key={i} className="use-tag">{use}</span>
                ))}
              </div>
            </div>

            {/* PK */}
            <div className="detail-card pk-card">
              <h4>🧪 Pharmacokinetics</h4>
              <div className="pk-grid">
                <div className="pk-item">
                  <span className="pk-label">Half-life</span>
                  <span className="pk-value">{drugInfo.half_life || 'N/A'}</span>
                </div>
                <div className="pk-item">
                  <span className="pk-label">Metabolism</span>
                  <span className="pk-value">{drugInfo.metabolism || 'N/A'}</span>
                </div>
              </div>
            </div>

            {/* Side Effects */}
            <div className="detail-card">
              <h4>⚠️ Side Effects</h4>
              <div className="side-effects-table">
                <div className="se-table-header">
                  <span>Effect</span>
                  <span>Severity</span>
                  <span>Frequency</span>
                </div>
                {(drugInfo.side_effects || []).map((se: any, i: number) => (
                  <div key={i} className="se-table-row">
                    <span>{se.effect}</span>
                    <span style={{ color: severityColors[se.severity] || '#6b7280', fontWeight: 600 }}>
                      {se.severity}
                    </span>
                    <span className="se-freq">{se.frequency}</span>
                  </div>
                ))}
              </div>
            </div>

            {/* Contraindications */}
            <div className="detail-card">
              <h4>🚫 Contraindications</h4>
              <ul className="contra-list">
                {(drugInfo.contraindications || []).map((c: string, i: number) => (
                  <li key={i}>{c}</li>
                ))}
              </ul>
            </div>

            {/* Monitoring */}
            <div className="detail-card">
              <h4>👁️ Monitoring Parameters</h4>
              <ul className="contra-list">
                {(drugInfo.monitoring || []).map((m: string, i: number) => (
                  <li key={i}>{m}</li>
                ))}
              </ul>
            </div>
          </div>
        )}
      </div>
    </div>
  );
};

export default DrugInfo;
