import React, { useState } from 'react';
import DrugChecker from './components/DrugChecker';
import NLPParser from './components/NLPParser';
import DrugInfo from './components/DrugInfo';
import Header from './components/Header';
import './styles/App.css';

type Tab = 'checker' | 'nlp' | 'info';

function App() {
  const [activeTab, setActiveTab] = useState<Tab>('checker');

  return (
    <div className="app">
      <Header />
      <nav className="nav-tabs">
        <button
          className={`nav-tab ${activeTab === 'checker' ? 'active' : ''}`}
          onClick={() => setActiveTab('checker')}
        >
          <span className="tab-icon">⚗️</span>
          Drug Interaction Checker
        </button>
        <button
          className={`nav-tab ${activeTab === 'nlp' ? 'active' : ''}`}
          onClick={() => setActiveTab('nlp')}
        >
          <span className="tab-icon">📋</span>
          Prescription Parser (NLP)
        </button>
        <button
          className={`nav-tab ${activeTab === 'info' ? 'active' : ''}`}
          onClick={() => setActiveTab('info')}
        >
          <span className="tab-icon">💊</span>
          Drug Information
        </button>
      </nav>

      <main className="main-content">
        {activeTab === 'checker' && <DrugChecker />}
        {activeTab === 'nlp' && <NLPParser />}
        {activeTab === 'info' && <DrugInfo />}
      </main>

      <footer className="footer">
        <p>⚕️ For educational and informational purposes only. Always consult a licensed healthcare professional.</p>
      </footer>
    </div>
  );
}

export default App;
