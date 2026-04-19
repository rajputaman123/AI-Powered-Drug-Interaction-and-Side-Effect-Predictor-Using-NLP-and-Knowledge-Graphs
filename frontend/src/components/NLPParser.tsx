import React, { useState } from 'react';
import { parsePrescription, checkInteractions } from '../utils/api';

const SAMPLE_PRESCRIPTIONS = [
  `Patient: John Doe, Age 65
Rx:
1. Warfarin 5mg once daily - for atrial fibrillation
2. Aspirin 81mg once daily - for cardiac protection
3. Omeprazole 20mg once daily - for GI protection
4. Metformin 500mg twice daily - for type 2 diabetes`,

  `Patient: Jane Smith, Age 45
Current Medications:
- Sertraline 50mg (Zoloft) OD for depression
- Tramadol 50mg PRN for back pain
- Ibuprofen 400mg TDS for inflammation`,

  `Prescription for: Mr. Kumar
Atorvastatin (Lipitor) 40mg - take at bedtime
Lisinopril 10mg - once daily for BP
Metformin 850mg - twice daily with meals
Amlodipine 5mg - once daily`,
];

const NLPParser: React.FC = () => {
  const [inputText, setInputText] = useState('');
  const [loading, setLoading] = useState(false);
  const [parsed, setParsed] = useState<any>(null);
  const [interactions, setInteractions] = useState<any>(null);
  const [checkingInteractions, setCheckingInteractions] = useState(false);

  const handleParse = async () => {
    if (!inputText.trim()) return;
    setLoading(true);
    setParsed(null);
    setInteractions(null);
    try {
      const res = await parsePrescription(inputText);
      setParsed(res.data);
    } catch (err) {
      console.error(err);
    }
    setLoading(false);
  };

  const handleCheckInteractions = async () => {
    if (!parsed || parsed.drug_names.length < 2) return;
    setCheckingInteractions(true);
    try {
      const res = await checkInteractions(parsed.drug_names);
      setInteractions(res.data);
    } catch (err) {
      console.error(err);
    }
    setCheckingInteractions(false);
  };

  const loadSample = (sample: string) => {
    setInputText(sample);
    setParsed(null);
    setInteractions(null);
  };

  const confidenceColor = (conf: number) => {
    if (conf >= 0.95) return '#22c55e';
    if (conf >= 0.8) return '#f59e0b';
    return '#ef4444';
  };

  return (
    <div className="nlp-parser">
      <div className="nlp-intro">
        <h2>📋 Prescription Parser (NLP Engine)</h2>
        <p>
          Paste a prescription, clinical note, or any medical text. Our NLP engine will automatically 
          extract drug names, detect dosages, and analyze interactions.
        </p>
      </div>

      {/* Sample Buttons */}
      <div className="sample-section">
        <span className="sample-label">Try a sample prescription:</span>
        <div className="sample-buttons">
          {SAMPLE_PRESCRIPTIONS.map((_, idx) => (
            <button
              key={idx}
              className="sample-btn"
              onClick={() => loadSample(SAMPLE_PRESCRIPTIONS[idx])}
            >
              Sample {idx + 1}
            </button>
          ))}
        </div>
      </div>

      {/* Text Input */}
      <div className="nlp-input-section">
        <textarea
          className="nlp-textarea"
          rows={8}
          placeholder="Paste prescription or clinical notes here...

Example:
Patient on Warfarin 5mg daily, Aspirin 81mg, and Metformin 500mg twice daily..."
          value={inputText}
          onChange={e => setInputText(e.target.value)}
        />
        <div className="nlp-actions">
          <span className="char-count">{inputText.length} characters</span>
          <button className="clear-btn" onClick={() => { setInputText(''); setParsed(null); setInteractions(null); }}>
            Clear
          </button>
          <button
            className={`parse-btn ${loading ? 'loading' : ''}`}
            onClick={handleParse}
            disabled={loading || !inputText.trim()}
          >
            {loading ? '⟳ Parsing...' : '🔍 Extract Drugs (NLP)'}
          </button>
        </div>
      </div>

      {/* Parse Results */}
      {parsed && (
        <div className="parse-results">
          <div className="parse-header">
            <h3>🧬 NLP Extraction Results</h3>
            <span className="found-count">{parsed.total_found} drug(s) detected</span>
          </div>

          {parsed.extracted_drugs.length > 0 ? (
            <>
              <div className="extracted-drugs-grid">
                {parsed.extracted_drugs.map((drug: any, idx: number) => (
                  <div key={idx} className="extracted-drug-card">
                    <div className="drug-card-top">
                      <span className="extracted-name">💊 {drug.canonical_name}</span>
                      <span
                        className="confidence-badge"
                        style={{ color: confidenceColor(drug.confidence) }}
                      >
                        {Math.round(drug.confidence * 100)}% confidence
                      </span>
                    </div>
                    <div className="drug-card-bottom">
                      <span className="matched-as">Matched: "{drug.matched_text}"</span>
                      {drug.context && <span className="match-context">{drug.context}</span>}
                    </div>
                  </div>
                ))}
              </div>

              {/* Dosages */}
              {Object.keys(parsed.dosages || {}).length > 0 && (
                <div className="dosage-section">
                  <h4>💉 Detected Dosages</h4>
                  <div className="dosage-grid">
                    {Object.entries(parsed.dosages).map(([drug, dose]: [string, any]) => (
                      <span key={drug} className="dosage-tag">
                        {drug}: <strong>{dose}</strong>
                      </span>
                    ))}
                  </div>
                </div>
              )}

              {/* Frequency */}
              {parsed.frequencies?.detected && (
                <div className="frequency-section">
                  <h4>🕐 Detected Frequency</h4>
                  <span className="frequency-tag">{parsed.frequencies.detected}</span>
                </div>
              )}

              {/* Check Interactions */}
              {parsed.drug_names.length >= 2 && (
                <div className="nlp-interaction-action">
                  <button
                    className={`check-interactions-btn ${checkingInteractions ? 'loading' : ''}`}
                    onClick={handleCheckInteractions}
                    disabled={checkingInteractions}
                  >
                    {checkingInteractions
                      ? '⟳ Analyzing...'
                      : `⚗️ Check Interactions Between ${parsed.drug_names.length} Drugs`}
                  </button>
                </div>
              )}
            </>
          ) : (
            <div className="no-drugs-found">
              <span>🔍</span>
              <p>No drugs found in the text. Try adding drug names like Warfarin, Aspirin, Metformin, etc.</p>
            </div>
          )}
        </div>
      )}

      {/* Interaction Results from NLP */}
      {interactions && (
        <div className="nlp-interactions">
          <div className={`risk-banner risk-${interactions.overall_risk}`}>
            <strong>Overall Risk: {interactions.overall_risk.toUpperCase()}</strong>
            <p>{interactions.summary}</p>
          </div>

          {interactions.interactions_found.length > 0 && (
            <div className="nlp-int-list">
              <h4>Detected Interactions:</h4>
              {interactions.interactions_found.map((int: any, idx: number) => (
                <div key={idx} className={`nlp-int-item severity-card-${int.severity}`}>
                  <span className="int-drugs">{int.drug1} ↔ {int.drug2}</span>
                  <span className={`int-severity sev-${int.severity}`}>{int.severity.toUpperCase()}</span>
                  <p className="int-desc">{int.description}</p>
                  <p className="int-rec">💡 {int.recommendation}</p>
                </div>
              ))}
            </div>
          )}
        </div>
      )}
    </div>
  );
};

export default NLPParser;
