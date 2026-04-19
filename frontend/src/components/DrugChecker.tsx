import React, { useState, useRef, useEffect } from 'react';
import { searchDrugs, checkInteractions, getSideEffects, getGraphData } from '../utils/api';
import InteractionResults from './InteractionResults';
import SideEffectsPanel from './SideEffectsPanel';
import KnowledgeGraph from './KnowledgeGraph';

interface Drug {
  name: string;
  generic_name: string;
  class: string;
}

interface InteractionResult {
  drugs_checked: string[];
  interactions_found: any[];
  no_interaction_pairs: any[];
  unknown_drugs: string[];
  total_interactions: number;
  overall_risk: string;
  summary: string;
  recommendations: any[];
}

const DrugChecker: React.FC = () => {
  const [searchQuery, setSearchQuery] = useState('');
  const [searchResults, setSearchResults] = useState<Drug[]>([]);
  const [selectedDrugs, setSelectedDrugs] = useState<Drug[]>([]);
  const [loading, setLoading] = useState(false);
  const [checking, setChecking] = useState(false);
  const [results, setResults] = useState<InteractionResult | null>(null);
  const [sideEffects, setSideEffects] = useState<any>(null);
  const [graphData, setGraphData] = useState<any>(null);
  const [activeResultTab, setActiveResultTab] = useState<'interactions' | 'sideeffects' | 'graph'>('interactions');
  const [showDropdown, setShowDropdown] = useState(false);
  const searchRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    const handleClickOutside = (e: MouseEvent) => {
      if (searchRef.current && !searchRef.current.contains(e.target as Node)) {
        setShowDropdown(false);
      }
    };
    document.addEventListener('mousedown', handleClickOutside);
    return () => document.removeEventListener('mousedown', handleClickOutside);
  }, []);

  const handleSearch = async (query: string) => {
    setSearchQuery(query);
    if (query.length < 2) {
      setSearchResults([]);
      setShowDropdown(false);
      return;
    }
    setLoading(true);
    try {
      const res = await searchDrugs(query);
      setSearchResults(res.data);
      setShowDropdown(true);
    } catch (err) {
      console.error(err);
    }
    setLoading(false);
  };

  const addDrug = (drug: Drug) => {
    if (!selectedDrugs.find(d => d.name === drug.name)) {
      setSelectedDrugs([...selectedDrugs, drug]);
    }
    setSearchQuery('');
    setSearchResults([]);
    setShowDropdown(false);
    setResults(null);
    setSideEffects(null);
    setGraphData(null);
  };

  const removeDrug = (drugName: string) => {
    setSelectedDrugs(selectedDrugs.filter(d => d.name !== drugName));
    setResults(null);
    setSideEffects(null);
    setGraphData(null);
  };

  const handleCheck = async () => {
    if (selectedDrugs.length < 2) return;
    setChecking(true);
    const drugNames = selectedDrugs.map(d => d.name);
    try {
      const [intRes, seRes, gRes] = await Promise.all([
        checkInteractions(drugNames),
        getSideEffects(drugNames),
        getGraphData(drugNames),
      ]);
      setResults(intRes.data);
      setSideEffects(seRes.data);
      setGraphData(gRes.data);
      setActiveResultTab('interactions');
    } catch (err) {
      console.error(err);
    }
    setChecking(false);
  };

  const getSeverityClass = (severity: string) => {
    switch (severity) {
      case 'major': case 'contraindicated': return 'severity-major';
      case 'moderate': return 'severity-moderate';
      case 'minor': return 'severity-minor';
      default: return 'severity-none';
    }
  };

  const getRiskBadge = (risk: string) => {
    const map: Record<string, { label: string; class: string }> = {
      high: { label: '🔴 HIGH RISK', class: 'risk-high' },
      medium: { label: '🟡 MODERATE RISK', class: 'risk-medium' },
      low: { label: '🟢 LOW RISK', class: 'risk-low' },
      none: { label: '✅ NO INTERACTIONS', class: 'risk-none' },
    };
    return map[risk] || map['none'];
  };

  return (
    <div className="drug-checker">
      <div className="checker-intro">
        <h2>AI-Powered Drug Interaction Checker</h2>
        <p>Add 2 or more medications to analyze potential interactions, side effects, and get AI-powered clinical recommendations using our knowledge graph.</p>
      </div>

      {/* Drug Search */}
      <div className="search-section" ref={searchRef}>
        <div className="search-box">
          <span className="search-icon">🔍</span>
          <input
            type="text"
            placeholder="Search drug by name or brand (e.g., Warfarin, Aspirin, Lipitor)..."
            value={searchQuery}
            onChange={e => handleSearch(e.target.value)}
            className="search-input"
            onFocus={() => searchResults.length > 0 && setShowDropdown(true)}
          />
          {loading && <span className="search-loader">⟳</span>}
        </div>

        {showDropdown && searchResults.length > 0 && (
          <div className="search-dropdown">
            {searchResults.map(drug => (
              <div
                key={drug.name}
                className="search-result-item"
                onClick={() => addDrug(drug)}
              >
                <div className="drug-result-name">{drug.name}</div>
                <div className="drug-result-meta">
                  <span className="drug-generic">{drug.generic_name}</span>
                  <span className={`drug-class-tag ${getSeverityClass('none')}`}>{drug.class}</span>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>

      {/* Selected Drugs */}
      {selectedDrugs.length > 0 && (
        <div className="selected-drugs">
          <h3>Selected Medications ({selectedDrugs.length})</h3>
          <div className="drug-pills">
            {selectedDrugs.map(drug => (
              <div key={drug.name} className="drug-pill">
                <span className="pill-name">💊 {drug.name}</span>
                <span className="pill-class">{drug.class}</span>
                <button className="pill-remove" onClick={() => removeDrug(drug.name)}>✕</button>
              </div>
            ))}
          </div>
          <button
            className={`check-button ${checking ? 'loading' : ''} ${selectedDrugs.length < 2 ? 'disabled' : ''}`}
            onClick={handleCheck}
            disabled={selectedDrugs.length < 2 || checking}
          >
            {checking ? (
              <><span className="btn-spinner">⟳</span> Analyzing interactions...</>
            ) : (
              <><span>🔬</span> Analyze {selectedDrugs.length} Drug Interactions</>
            )}
          </button>
          {selectedDrugs.length < 2 && (
            <p className="check-hint">Add at least 2 drugs to check interactions</p>
          )}
        </div>
      )}

      {/* Results */}
      {results && (
        <div className="results-section">
          {/* Risk Banner */}
          <div className={`risk-banner ${getRiskBadge(results.overall_risk).class}`}>
            <span className="risk-label">{getRiskBadge(results.overall_risk).label}</span>
            <p className="risk-summary">{results.summary}</p>
          </div>

          {/* Result Tabs */}
          <div className="result-tabs">
            <button
              className={`result-tab ${activeResultTab === 'interactions' ? 'active' : ''}`}
              onClick={() => setActiveResultTab('interactions')}
            >
              ⚠️ Interactions ({results.total_interactions})
            </button>
            <button
              className={`result-tab ${activeResultTab === 'sideeffects' ? 'active' : ''}`}
              onClick={() => setActiveResultTab('sideeffects')}
            >
              📊 Side Effects
            </button>
            <button
              className={`result-tab ${activeResultTab === 'graph' ? 'active' : ''}`}
              onClick={() => setActiveResultTab('graph')}
            >
              🕸️ Knowledge Graph
            </button>
          </div>

          {activeResultTab === 'interactions' && (
            <InteractionResults results={results} />
          )}
          {activeResultTab === 'sideeffects' && sideEffects && (
            <SideEffectsPanel sideEffects={sideEffects} />
          )}
          {activeResultTab === 'graph' && graphData && (
            <KnowledgeGraph graphData={graphData} />
          )}
        </div>
      )}

      {/* Empty state */}
      {selectedDrugs.length === 0 && !results && (
        <div className="empty-state">
          <div className="empty-icon">💊</div>
          <h3>Start by searching for a medication</h3>
          <p>Our database contains 15+ commonly prescribed drugs with comprehensive interaction data</p>
          <div className="quick-add-section">
            <p className="quick-add-label">Quick add common drugs:</p>
            <div className="quick-tags">
              {['Warfarin', 'Aspirin', 'Metformin', 'Lisinopril', 'Atorvastatin', 'Sertraline'].map(drug => (
                <button
                  key={drug}
                  className="quick-tag"
                  onClick={() => addDrug({ name: drug, generic_name: drug, class: '' })}
                >
                  {drug}
                </button>
              ))}
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

export default DrugChecker;
