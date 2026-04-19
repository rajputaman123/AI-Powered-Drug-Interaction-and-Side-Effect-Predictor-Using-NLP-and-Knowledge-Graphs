import React from 'react';

const Header: React.FC = () => {
  return (
    <header className="header">
      <div className="header-content">
        <div className="logo">
          <span className="logo-icon">🧬</span>
          <div className="logo-text">
            <h1>RxGuard AI</h1>
            <span className="logo-subtitle">Drug Interaction & Side Effect Predictor</span>
          </div>
        </div>
        <div className="header-badges">
          <span className="badge badge-nlp">NLP Powered</span>
          <span className="badge badge-kg">Knowledge Graph</span>
          <span className="badge badge-ai">AI Analysis</span>
        </div>
      </div>
    </header>
  );
};

export default Header;
